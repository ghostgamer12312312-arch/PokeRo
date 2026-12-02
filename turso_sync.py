"""Supabase Storage cloud backup/restore for PokeRo."""

from __future__ import annotations

import gzip
import os
import sqlite3
import tempfile
import threading
import time
from datetime import datetime, timezone

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

import httpx

SUPABASE_URL = (os.environ.get("SUPABASE_URL") or "").strip().rstrip("/")
SUPABASE_SERVICE_KEY = (os.environ.get("SUPABASE_SERVICE_KEY") or "").strip()
SUPABASE_BUCKET = (os.environ.get("SUPABASE_BUCKET") or "pokero-backups").strip()
BACKUP_INTERVAL = int(os.environ.get("SUPABASE_BACKUP_INTERVAL") or "60")
SNAPSHOT_INTERVAL = int(os.environ.get("SUPABASE_SNAPSHOT_INTERVAL") or "3600")
SNAPSHOT_KEEP = int(os.environ.get("SUPABASE_SNAPSHOT_KEEP") or "48")

SYNCED_DBS = ("ZNX.db", "t1727372828728stereolodu8.db")

_push_lock = threading.Lock()
_background_started = False
_last_snapshot = 0.0


def turso_enabled() -> bool:
    return bool(SUPABASE_URL and SUPABASE_SERVICE_KEY)


def _headers() -> dict[str, str]:
    return {
        "Authorization": f"Bearer {SUPABASE_SERVICE_KEY}",
        "apikey": SUPABASE_SERVICE_KEY,
    }


def _dump_db(path: str) -> bytes:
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


def _upload_object(object_path: str, blob: bytes, *, timeout: float = 60.0) -> None:
    url = f"{SUPABASE_URL}/storage/v1/object/{SUPABASE_BUCKET}/{object_path}"
    headers = {
        **_headers(),
        "Content-Type": "application/gzip",
        "x-upsert": "true",
    }
    resp = httpx.post(url, headers=headers, content=blob, timeout=timeout)
    if resp.status_code >= 300:
        raise RuntimeError(f"Supabase upload HTTP {resp.status_code}: {resp.text[:300]}")


def _prune_snapshots(db_name: str, keep: int) -> None:
    """Keep the newest timestamped snapshots, delete the rest."""
    if keep <= 0:
        return
    stem = db_name.rsplit(".", 1)[0]
    prefix = f"{stem}_"
    url = f"{SUPABASE_URL}/storage/v1/object/list/{SUPABASE_BUCKET}"
    payload = {"prefix": prefix, "limit": 1000,
               "sortBy": {"column": "updated_at", "order": "desc"}}
    resp = httpx.post(url, headers={**_headers(), "Content-Type": "application/json"},
                      json=payload, timeout=30)
    if resp.status_code >= 300:
        return
    old = [x.get("name") for x in resp.json()
           if str(x.get("name", "")).startswith(prefix)][keep:]
    for name in old:
        try:
            httpx.delete(f"{SUPABASE_URL}/storage/v1/object/{SUPABASE_BUCKET}/{name}",
                         headers=_headers(), timeout=30)
        except Exception:
            pass


def push_db(path: str, *, timeout: float = 60.0, snapshot: bool = False) -> str | None:
    if not turso_enabled() or not os.path.exists(path):
        return None
    if not _push_lock.acquire(blocking=False):
        return None
    try:
        blob = _dump_db(path)
        db_name = os.path.basename(path)
        _upload_object(f"{db_name}.gz", blob, timeout=timeout)
        if snapshot:
            stem = db_name.rsplit(".", 1)[0]
            stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
            snap_name = f"{stem}_{stamp}.db.gz"
            _upload_object(snap_name, blob, timeout=timeout)
            _prune_snapshots(db_name, SNAPSHOT_KEEP)
            print(f"[SUPABASE] Snapshot saved: {snap_name}")
        return datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
    finally:
        _push_lock.release()


def pull_db(path: str, *, timeout: float = 60.0) -> bool:
    if not turso_enabled():
        return False
    db_name = os.path.basename(path)
    object_path = f"{db_name}.gz"
    url = f"{SUPABASE_URL}/storage/v1/object/{SUPABASE_BUCKET}/{object_path}"
    resp = httpx.get(url, headers=_headers(), timeout=timeout)
    if resp.status_code in (400, 404):
        return False
    if resp.status_code >= 300:
        raise RuntimeError(f"Supabase download HTTP {resp.status_code}: {resp.text[:300]}")
    _restore_db(path, resp.content)
    return True


def _local_has_data(path: str) -> bool:
    if not os.path.exists(path):
        return False
    try:
        con = sqlite3.connect(path)
        try:
            row = con.execute(
                "SELECT count(*) FROM sqlite_master WHERE type='table' AND name='users'"
            ).fetchone()
            if not row or row == 0:
                return False
            n = con.execute("SELECT count(*) FROM users").fetchone()
            return int((n[0] if n else 0) or 0) > 0
        finally:
            con.close()
    except sqlite3.Error:
        return False


def sync_on_startup() -> None:
    if not turso_enabled():
        print("[SUPABASE] Disabled (SUPABASE_URL or SUPABASE_SERVICE_KEY missing)")
        return
    for db_name in SYNCED_DBS:
        try:
            if not _local_has_data(db_name):
                if pull_db(db_name):
                    print(f"[SUPABASE] Restored {db_name} from cloud backup!")
                else:
                    if os.path.exists(db_name):
                        bid = push_db(db_name)
                        if bid:
                            print(f"[SUPABASE] Seeded new cloud backup for {db_name}")
            else:
                bid = push_db(db_name)
                if bid:
                    print(f"[SUPABASE] Pushed local {db_name} to cloud id={bid}")
        except Exception as e:
            print(f"[SUPABASE] Startup sync failed for {db_name}: {e}")


def push_all(*, snapshot: bool = False) -> None:
    if not turso_enabled():
        return
    for db_name in SYNCED_DBS:
        try:
            bid = push_db(db_name, snapshot=snapshot)
            if bid:
                print(f"[SUPABASE] Backup saved: {db_name} ({bid})")
        except Exception as e:
            print(f"[SUPABASE] Push failed for {db_name}: {e}")


def push_all_safe() -> None:
    try:
        push_all(snapshot=True)
    except Exception:
        pass


def start_background_sync() -> None:
    global _background_started
    if not turso_enabled() or _background_started:
        return
    _background_started = True

    def _loop() -> None:
        global _last_snapshot
        while True:
            time.sleep(max(30, BACKUP_INTERVAL))
            try:
                due = (time.time() - _last_snapshot) >= SNAPSHOT_INTERVAL
                push_all(snapshot=due)
                if due:
                    _last_snapshot = time.time()
            except Exception:
                pass

    threading.Thread(target=_loop, name="supabase-backup", daemon=True).start()
    print(f"[SUPABASE] Background sync active every {BACKUP_INTERVAL}s")
