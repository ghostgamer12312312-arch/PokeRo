"""Supabase Storage backup/restore for PokeRo.

The bot keeps using local SQLite (all sqlite3 call sites untouched). This
module ships a gzip'd consistent snapshot of the game DBs to a Supabase
Storage bucket over HTTPS and pulls it back on first boot of a fresh machine,
so trainer data survives restarts and redeploys.

Env (set in .env or the host panel):
  SUPABASE_URL                e.g. https://abcdefgh.supabase.co
  SUPABASE_SERVICE_KEY        service_role key (bypasses RLS)
  SUPABASE_BUCKET             storage bucket name (private is fine)
  SUPABASE_BACKUP_INTERVAL    seconds between background pushes (default 300)

Object layout inside the bucket:
  backups/<db_name>.gz        (single rolling latest snapshot per DB)
"""

from __future__ import annotations

import gzip
import os
import sqlite3
import tempfile
import threading
import time

try:
    from dotenv import load_dotenv

    load_dotenv()
except Exception:  # dotenv optional — panel env vars still work
    pass

import httpx

SUPABASE_URL = (os.environ.get("SUPABASE_URL") or "").strip().rstrip("/")
SUPABASE_SERVICE_KEY = (os.environ.get("SUPABASE_SERVICE_KEY") or "").strip()
SUPABASE_BUCKET = (os.environ.get("SUPABASE_BUCKET") or "pokero-backups").strip()
SUPABASE_BACKUP_INTERVAL = int(os.environ.get("SUPABASE_BACKUP_INTERVAL") or "300")

# pokeapi_cache.db is intentionally excluded (rebuildable cache).
SYNCED_DBS = ("ZNX.db", "t1727372828728stereolodu8.db")

_push_lock = threading.Lock()
_background_started = False


def supabase_enabled() -> bool:
    return bool(SUPABASE_URL and SUPABASE_SERVICE_KEY and SUPABASE_BUCKET)


def _headers() -> dict:
    return {
        "Authorization": f"Bearer {SUPABASE_SERVICE_KEY}",
        "apikey": SUPABASE_SERVICE_KEY,
    }


def _object_path(db_name: str) -> str:
    return f"backups/{db_name}.gz"


def _object_url(db_name: str) -> str:
    return f"{SUPABASE_URL}/storage/v1/object/{SUPABASE_BUCKET}/{_object_path(db_name)}"


def _dump_db(path: str) -> bytes:
    """gzip a consistent snapshot of a SQLite file (WAL checkpointed first)."""
    src = sqlite3.connect(path, check_same_thread=False)
    try:
        try:
            src.execute("PRAGMA wal_checkpoint(TRUNCATE);")
        except sqlite3.Error:
            pass
        with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as tmp:
            tmp_path = tmp.name
        try:
            dst = sqlite3.connect(tmp_path)
            try:
                src.backup(dst)
            finally:
                dst.close()
            with open(tmp_path, "rb") as fh:
                return gzip.compress(fh.read(), compresslevel=6)
        finally:
            try:
                os.unlink(tmp_path)
            except OSError:
                pass
    finally:
        src.close()


def _restore_db(path: str, gz_bytes: bytes) -> None:
    raw = gzip.decompress(gz_bytes)
    directory = os.path.dirname(os.path.abspath(path)) or "."
    fd, tmp_path = tempfile.mkstemp(suffix=".db", dir=directory)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(raw)
        probe = sqlite3.connect(tmp_path)
        try:
            probe.execute("SELECT count(*) FROM sqlite_master")
        finally:
            probe.close()
        for suffix in ("", "-wal", "-shm"):
            stale = path + suffix
            if os.path.exists(stale):
                try:
                    os.unlink(stale)
                except OSError:
                    pass
        os.replace(tmp_path, path)
    finally:
        if os.path.exists(tmp_path):
            try:
                os.unlink(tmp_path)
            except OSError:
                pass


def _local_freshness(path: str) -> int:
    """Newest activity timestamp stored in the local SQLite DB (0 on error)."""
    try:
        con = sqlite3.connect(f"file:{path}?mode=ro", uri=True, timeout=5)
    except sqlite3.Error:
        return 0
    try:
        best = 0
        for table, col in (("users", "last_active"), ("users", "joined_at")):
            try:
                row = con.execute(
                    f'SELECT MAX("{col}") FROM "{table}"').fetchone()
                if row and isinstance(row[0], (int, float)):
                    best = max(best, int(row[0]))
            except sqlite3.Error:
                continue
        return best
    finally:
        con.close()


def _remote_freshness(db_name: str, *, timeout: float = 30.0) -> int:
    """Newest activity timestamp inside the cloud backup (0 if unavailable)."""
    try:
        resp = httpx.get(_object_url(db_name), headers=_headers(), timeout=timeout)
        if resp.status_code >= 300:
            return 0
        raw = gzip.decompress(resp.content)
        with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as tmp:
            tmp.write(raw)
            tmp_path = tmp.name
        try:
            return _local_freshness(tmp_path)
        finally:
            try:
                os.unlink(tmp_path)
            except OSError:
                pass
    except Exception:
        return 0


def _remote_last_modified(url: str, *, timeout: float = 15.0):
    try:
        resp = httpx.head(url, headers=_headers(), timeout=timeout)
        if resp.status_code >= 300:
            return None
        lm = resp.headers.get("last-modified")
        if not lm:
            return None
        from email.utils import parsedate_to_datetime
        return parsedate_to_datetime(lm).timestamp()
    except Exception:
        return None


def push_db(path: str, *, timeout: float = 90.0, force: bool = False) -> bool:
    """Upload a gzip'd copy of `path` to Supabase Storage. True on success.

    Stale-write guard: if the local file has not been touched since the cloud
    backup was last uploaded AND the cloud copy contains strictly newer
    activity, the push is skipped. This stops an old local copy (e.g. the
    repo's Dec-1 DB on a dev machine) from overwriting live production
    backups that are already ahead.
    """
    if not supabase_enabled() or not os.path.exists(path):
        return False
    if not _push_lock.acquire(blocking=False):
        return False
    try:
        db_name = os.path.basename(path)
        if not force:
            remote_lm = _remote_last_modified(_object_url(db_name))
            local_mtime = os.path.getmtime(path)
            if remote_lm and local_mtime < remote_lm - 60:
                remote_ts = _remote_freshness(db_name)
                local_ts = _local_freshness(path)
                if remote_ts and local_ts and remote_ts > local_ts:
                    print(f"[SUPABASE] skip {db_name}: cloud backup is newer "
                          f"({remote_ts} > {local_ts}); refusing stale overwrite")
                    return False
        blob = _dump_db(path)
        headers = _headers()
        headers["Content-Type"] = "application/gzip"
        headers["x-upsert"] = "true"
        resp = httpx.put(_object_url(os.path.basename(path)),
                         headers=headers, content=blob, timeout=timeout)
        if resp.status_code >= 300:
            print(f"[SUPABASE] upload {os.path.basename(path)} failed "
                  f"HTTP {resp.status_code}: {resp.text[:200]}")
            return False
        return True
    except Exception as e:
        print(f"[SUPABASE] upload error: {e}")
        return False
    finally:
        _push_lock.release()


def pull_db(path: str, *, timeout: float = 90.0) -> bool:
    """Download the latest backup for `path` from Supabase. True on success."""
    if not supabase_enabled():
        return False
    try:
        resp = httpx.get(_object_url(os.path.basename(path)),
                         headers=_headers(), timeout=timeout)
        if resp.status_code == 404:
            return False
        if resp.status_code >= 300:
            print(f"[SUPABASE] download {os.path.basename(path)} failed "
                  f"HTTP {resp.status_code}: {resp.text[:200]}")
            return False
        _restore_db(path, resp.content)
        return True
    except Exception as e:
        print(f"[SUPABASE] download error: {e}")
        return False


def _local_has_data(path: str) -> bool:
    if not os.path.exists(path):
        return False
    try:
        con = sqlite3.connect(path)
        try:
            row = con.execute(
                "SELECT count(*) FROM sqlite_master WHERE type='table' AND name='users'"
            ).fetchone()
            if not row or row[0] == 0:
                return False
            n = con.execute("SELECT count(*) FROM users").fetchone()[0]
            return (n or 0) > 0
        finally:
            con.close()
    except sqlite3.Error:
        return False


def sync_on_startup() -> None:
    """Call once at bot start (before init_db). Pulls cloud data if local is empty."""
    if not supabase_enabled():
        return
    print(f"[SUPABASE] backup target: bucket={SUPABASE_BUCKET} url={SUPABASE_URL}")
    for db_name in SYNCED_DBS:
        path = db_name
        try:
            if not _local_has_data(path):
                if pull_db(path):
                    print(f"[SUPABASE] Restored {path} from cloud backup")
                elif os.path.exists(path):
                    if push_db(path):
                        print(f"[SUPABASE] Seeded cloud backup for {path}")
            else:
                if push_db(path):
                    print(f"[SUPABASE] Pushed local {path} to cloud")
        except Exception as e:
            print(f"[SUPABASE] startup sync failed for {path}: {e}")


def push_all() -> None:
    if not supabase_enabled():
        return
    for db_name in SYNCED_DBS:
        try:
            if push_db(db_name):
                print(f"[SUPABASE] Backup pushed {db_name}")
        except Exception as e:
            print(f"[SUPABASE] push failed for {db_name}: {e}")


def push_all_safe() -> None:
    """Never raise — for shutdown hooks where an error must not block exit."""
    try:
        push_all()
    except Exception:
        pass


def start_background_sync() -> None:
    """Daemon thread: push a fresh backup every SUPABASE_BACKUP_INTERVAL seconds."""
    global _background_started
    if not supabase_enabled() or _background_started:
        return
    _background_started = True

    def _loop() -> None:
        while True:
            time.sleep(max(30, SUPABASE_BACKUP_INTERVAL))
            try:
                push_all()
            except Exception:
                pass

    threading.Thread(target=_loop, name="supabase-backup", daemon=True).start()
    print(f"[SUPABASE] Background backup every {SUPABASE_BACKUP_INTERVAL}s")


if __name__ == "__main__":
    import sys

    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if not supabase_enabled():
        print("SUPABASE_URL / SUPABASE_SERVICE_KEY / SUPABASE_BUCKET not set")
        raise SystemExit(1)
    if cmd == "push":
        force = "--force" in sys.argv[2:]
        for name in SYNCED_DBS:
            if not os.path.exists(name):
                continue
            ok = push_db(name, force=force)
            print(f"push {name}: {'OK' if ok else 'skipped/failed'}")
    elif cmd == "push-force":
        for name in SYNCED_DBS:
            if os.path.exists(name):
                print(f"push {name}: {'OK' if push_db(name, force=True) else 'failed'}")
    elif cmd == "pull":
        for name in SYNCED_DBS:
            print(f"pull {name}: {'OK' if pull_db(name) else 'no backup in cloud'}")
    elif cmd == "status":
        print("URL:", SUPABASE_URL, "bucket:", SUPABASE_BUCKET)
        for name in SYNCED_DBS:
            print(f"  {name}: local={'yes' if os.path.exists(name) else 'no'}")
    else:
        print("usage: supabase_sync.py push|pull|status")
