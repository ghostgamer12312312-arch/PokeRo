# Supabase Table Reference — PokeRo

Supabase project ref: `glbyyfztgqgkanygeryi`

Status: **72 tables and 477 columns were created in the `public` schema** by running `supabase_schema.sql` in the Supabase SQL Editor. You do not need to add them manually in Table Editor.

Open **Supabase Dashboard → Table Editor → public** to see all 72 tables.

## Tables (72)

`admin_details`, `admin_logs`, `admins`, `banned_users`, `battle_events`, `bot_settings`, `custom_images`, `eg_bank`, `eg_bounties`, `eg_bounty_contrib`, `eg_clan_allowances`, `eg_clan_members`, `eg_clan_raid_damage`, `eg_clan_raids`, `eg_clan_treasury`, `eg_clans`, `eg_market`, `eg_meta`, `eg_parties`, `eg_party_invites`, `eg_party_members`, `eg_raid_damage`, `eg_raid_fighters`, `eg_raid_parties`, `eg_raid_party_invites`, `eg_raid_party_members`, `eg_raids`, `eg_secret_boost`, `eg_tournament_matches`, `eg_tournaments`, `eg_trade_holdings`, `eg_trade_market`, `eg_trade_stats`, `eg_user_items`, `guardian_equipped`, `head_admin_details`, `head_admins`, `mega_stone_images`, `muted_users`, `mystery_gifts`, `player_cooldowns`, `queries`, `redeem_claims`, `redeem_codes`, `referral_milestones`, `referrals`, `roclash_battles`, `trade_sessions`, `user_buffs`, `user_chapters`, `user_crates`, `user_eggs`, `user_ever_rewards`, `user_gmax_orbs`, `user_guardians`, `user_gym_stages`, `user_gyms`, `user_hm_moves`, `user_incubator`, `user_pokemon`, `user_quests`, `user_settings`, `user_squads`, `user_stones`, `user_tms`, `user_tutor_moves`, `users`, `weekly_tm_purchases`, `winter_boss_damage`, `winter_items`, `winter_meta`, `winter_mission_claims`

## Total columns: 477

## Full column list

### admin_details (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |
| `username` | TEXT |  | `` |  |
| `first_name` | TEXT |  | `` |  |

### admin_logs (7 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `id` | INTEGER |  | `` | YES |
| `admin_id` | INTEGER |  | `` |  |
| `admin_name` | TEXT |  | `` |  |
| `action` | TEXT |  | `` |  |
| `target_id` | INTEGER |  | `` |  |
| `target_name` | TEXT |  | `` |  |
| `logged_at` | TEXT |  | `` |  |

### admins (1 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |

### banned_users (6 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |
| `ban_type` | TEXT |  | `'permanent'` |  |
| `reason` | TEXT |  | `` |  |
| `banned_by` | INTEGER |  | `` |  |
| `banned_at` | TEXT |  | `` |  |
| `expires_at` | INTEGER |  | `` |  |

### battle_events (4 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `id` | INTEGER |  | `` | YES |
| `user_id` | INTEGER | YES | `` |  |
| `event_type` | TEXT |  | `'wild'` |  |
| `created_at` | INTEGER | YES | `` |  |

### bot_settings (2 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `key` | TEXT |  | `` | YES |
| `value` | TEXT |  | `` |  |

### custom_images (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `name` | TEXT |  | `` | YES |
| `url` | TEXT | YES | `` |  |
| `updated_at` | INTEGER | YES | `` |  |

### eg_bank (5 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |
| `rupees` | INTEGER |  | `0` |  |
| `crystals` | INTEGER |  | `0` |  |
| `level` | INTEGER |  | `1` |  |
| `last_interest` | INTEGER |  | `0` |  |

### eg_bounties (5 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `target_id` | INTEGER |  | `` | YES |
| `total` | INTEGER |  | `` |  |
| `placed_by` | INTEGER |  | `` |  |
| `created_at` | INTEGER |  | `` |  |
| `expires_at` | INTEGER |  | `` |  |

### eg_bounty_contrib (5 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `id` | INTEGER |  | `` | YES |
| `target_id` | INTEGER |  | `` |  |
| `placer_id` | INTEGER |  | `` |  |
| `amount` | INTEGER |  | `` |  |
| `created_at` | INTEGER |  | `` |  |

### eg_clan_allowances (5 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `clan_id` | INTEGER |  | `` | YES |
| `user_id` | INTEGER |  | `` | YES |
| `item` | TEXT |  | `` | YES |
| `limit_qty` | INTEGER |  | `0` |  |
| `claimed_qty` | INTEGER |  | `0` |  |

### eg_clan_members (4 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |
| `clan_id` | INTEGER |  | `` |  |
| `role` | TEXT |  | `'member'` |  |
| `joined_at` | INTEGER |  | `` |  |

### eg_clan_raid_damage (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `raid_id` | INTEGER |  | `` | YES |
| `user_id` | INTEGER |  | `` | YES |
| `damage` | INTEGER |  | `0` |  |

### eg_clan_raids (10 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `id` | INTEGER |  | `` | YES |
| `clan_id` | INTEGER |  | `` |  |
| `boss` | TEXT |  | `` |  |
| `max_hp` | INTEGER |  | `` |  |
| `hp` | INTEGER |  | `` |  |
| `status` | TEXT |  | `'active'` |  |
| `started_by` | INTEGER |  | `` |  |
| `created_at` | INTEGER |  | `` |  |
| `expires_at` | INTEGER |  | `` |  |
| `rewards_json` | TEXT |  | `''` |  |

### eg_clan_treasury (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `clan_id` | INTEGER |  | `` | YES |
| `item` | TEXT |  | `` | YES |
| `qty` | INTEGER |  | `0` |  |

### eg_clans (12 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `id` | INTEGER |  | `` | YES |
| `name` | TEXT |  | `` |  |
| `tag` | TEXT |  | `` |  |
| `leader_id` | INTEGER |  | `` |  |
| `level` | INTEGER |  | `1` |  |
| `xp` | INTEGER |  | `0` |  |
| `vault` | INTEGER |  | `0` |  |
| `created_at` | INTEGER |  | `` |  |
| `description` | TEXT |  | `''` |  |
| `image_url` | TEXT |  | `''` |  |
| `group_link` | TEXT |  | `''` |  |
| `announce` | TEXT |  | `''` |  |

### eg_market (6 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `item` | TEXT |  | `` | YES |
| `name` | TEXT |  | `` |  |
| `price` | INTEGER |  | `` |  |
| `stock` | INTEGER |  | `` |  |
| `max_stock` | INTEGER |  | `` |  |
| `effect` | TEXT |  | `` |  |

### eg_meta (2 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `key` | TEXT |  | `` | YES |
| `value` | TEXT |  | `` |  |

### eg_parties (7 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `id` | INTEGER |  | `` | YES |
| `name` | TEXT |  | `` |  |
| `leader_id` | INTEGER |  | `` |  |
| `description` | TEXT |  | `''` |  |
| `image_url` | TEXT |  | `''` |  |
| `group_link` | TEXT |  | `''` |  |
| `created_at` | INTEGER |  | `` |  |

### eg_party_invites (4 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `party_id` | INTEGER |  | `` | YES |
| `user_id` | INTEGER |  | `` | YES |
| `invited_by` | INTEGER |  | `` |  |
| `created_at` | INTEGER |  | `` |  |

### eg_party_members (4 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `party_id` | INTEGER |  | `` |  |
| `user_id` | INTEGER |  | `` | YES |
| `role` | TEXT |  | `'member'` |  |
| `joined_at` | INTEGER |  | `` |  |

### eg_raid_damage (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `raid_id` | INTEGER |  | `` | YES |
| `user_id` | INTEGER |  | `` | YES |
| `damage` | INTEGER |  | `0` |  |

### eg_raid_fighters (6 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `raid_id` | INTEGER |  | `` | YES |
| `user_id` | INTEGER |  | `` | YES |
| `hp` | INTEGER |  | `0` |  |
| `max_hp` | INTEGER |  | `0` |  |
| `attempts` | INTEGER |  | `0` |  |
| `last_attack` | INTEGER |  | `0` |  |

### eg_raid_parties (5 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `id` | INTEGER |  | `` | YES |
| `raid_id` | INTEGER |  | `` |  |
| `leader_id` | INTEGER |  | `` |  |
| `created_at` | INTEGER |  | `` |  |
| `name` | TEXT |  | `''` |  |

### eg_raid_party_invites (4 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `party_id` | INTEGER |  | `` | YES |
| `user_id` | INTEGER |  | `` | YES |
| `invited_by` | INTEGER |  | `` |  |
| `created_at` | INTEGER |  | `` |  |

### eg_raid_party_members (2 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `party_id` | INTEGER |  | `` | YES |
| `user_id` | INTEGER |  | `` | YES |

### eg_raids (11 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `id` | INTEGER |  | `` | YES |
| `boss` | TEXT |  | `` |  |
| `title` | TEXT |  | `` |  |
| `max_hp` | INTEGER |  | `` |  |
| `hp` | INTEGER |  | `` |  |
| `chapter` | INTEGER |  | `1` |  |
| `status` | TEXT |  | `'active'` |  |
| `created_by` | INTEGER |  | `` |  |
| `created_at` | INTEGER |  | `` |  |
| `expires_at` | INTEGER |  | `` |  |
| `rewards_json` | TEXT |  | `''` |  |

### eg_secret_boost (8 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |
| `multiplier` | REAL |  | `3.0` |  |
| `level` | INTEGER |  | `150` |  |
| `iv` | INTEGER |  | `99` |  |
| `ev` | INTEGER |  | `150` |  |
| `roster` | INTEGER |  | `12` |  |
| `active` | INTEGER |  | `1` |  |
| `updated_at` | INTEGER |  | `0` |  |

### eg_tournament_matches (15 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `id` | INTEGER |  | `` | YES |
| `tid` | INTEGER |  | `` |  |
| `round` | INTEGER |  | `` |  |
| `slot` | INTEGER |  | `` |  |
| `p1` | INTEGER |  | `0` |  |
| `p2` | INTEGER |  | `0` |  |
| `winner` | INTEGER |  | `0` |  |
| `status` | TEXT |  | `'pending'` |  |
| `battle_id` | TEXT |  | `''` |  |
| `created_at` | INTEGER |  | `` |  |
| `mvp` | TEXT |  | `''` |  |
| `bets_json` | TEXT |  | `'[]'` |  |
| `bet_deadline` | INTEGER |  | `0` |  |
| `started_at` | INTEGER |  | `0` |  |
| `finished_at` | INTEGER |  | `0` |  |

### eg_tournaments (23 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `id` | INTEGER |  | `` | YES |
| `name` | TEXT |  | `` |  |
| `status` | TEXT |  | `` |  |
| `slots` | INTEGER |  | `` |  |
| `fee` | INTEGER |  | `` |  |
| `prize` | INTEGER |  | `` |  |
| `players` | TEXT |  | `''` |  |
| `bracket` | TEXT |  | `''` |  |
| `champion` | INTEGER |  | `0` |  |
| `created_at` | INTEGER |  | `` |  |
| `prize_json` | TEXT |  | `''` |  |
| `chat_id` | INTEGER |  | `0` |  |
| `host_id` | INTEGER |  | `0` |  |
| `format` | TEXT |  | `'Open Tier · 6v6'` |  |
| `active_match_num` | INTEGER |  | `0` |  |
| `rounds_json` | TEXT |  | `'{}'` |  |
| `avatars_json` | TEXT |  | `'{}'` |  |
| `bets_json` | TEXT |  | `'{}'` |  |
| `bracket_msg_id` | INTEGER |  | `0` |  |
| `reg_msg_id` | INTEGER |  | `0` |  |
| `champion_name` | TEXT |  | `''` |  |
| `entry_paid` | TEXT |  | `''` |  |
| `finished_at` | INTEGER |  | `0` |  |

### eg_trade_holdings (4 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |
| `item` | TEXT |  | `` | YES |
| `qty` | INTEGER |  | `0` |  |
| `avg_price` | REAL |  | `0` |  |

### eg_trade_market (5 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `item` | TEXT |  | `` | YES |
| `name` | TEXT |  | `` |  |
| `base_price` | INTEGER |  | `` |  |
| `price` | INTEGER |  | `` |  |
| `stock` | INTEGER |  | `999999` |  |

### eg_trade_stats (2 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |
| `profit` | INTEGER |  | `0` |  |

### eg_user_items (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |
| `item` | TEXT |  | `` | YES |
| `qty` | INTEGER |  | `0` |  |

### guardian_equipped (2 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |
| `guardian_id` | INTEGER | YES | `` |  |

### head_admin_details (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |
| `username` | TEXT |  | `` |  |
| `first_name` | TEXT |  | `` |  |

### head_admins (1 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |

### mega_stone_images (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `stone_name` | TEXT |  | `` | YES |
| `file_id` | TEXT | YES | `` |  |
| `image_url` | TEXT |  | `''` |  |

### muted_users (5 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |
| `reason` | TEXT |  | `` |  |
| `muted_by` | INTEGER |  | `` |  |
| `muted_at` | TEXT |  | `` |  |
| `expires_at` | INTEGER |  | `` |  |

### mystery_gifts (2 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |
| `last_claim` | TEXT |  | `` |  |

### player_cooldowns (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER | YES | `` | YES |
| `command` | TEXT | YES | `` | YES |
| `last_ts` | INTEGER | YES | `` |  |

### queries (6 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `query_id` | TEXT |  | `` | YES |
| `user_id` | INTEGER | YES | `` |  |
| `username` | TEXT |  | `''` |  |
| `trainer_name` | TEXT |  | `''` |  |
| `query_text` | TEXT | YES | `` |  |
| `created_at` | INTEGER | YES | `` |  |

### redeem_claims (2 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER | YES | `` | YES |
| `code` | TEXT | YES | `` | YES |

### redeem_codes (6 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `code` | TEXT |  | `` | YES |
| `rewards` | TEXT | YES | `` |  |
| `usage_count` | INTEGER |  | `0` |  |
| `usage_limit` | INTEGER |  | `` |  |
| `created_by` | INTEGER |  | `` |  |
| `created_at` | INTEGER |  | `` |  |

### referral_milestones (2 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER | YES | `` | YES |
| `milestone` | INTEGER | YES | `` | YES |

### referrals (6 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `id` | INTEGER |  | `` | YES |
| `referrer_id` | INTEGER | YES | `` |  |
| `referred_id` | INTEGER | YES | `` |  |
| `is_valid` | INTEGER |  | `0` |  |
| `joined_at` | INTEGER |  | `0` |  |
| `validated_at` | INTEGER |  | `0` |  |

### roclash_battles (13 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `battle_id` | TEXT |  | `` | YES |
| `p1_id` | INTEGER | YES | `` |  |
| `p2_id` | INTEGER | YES | `` |  |
| `p1_name` | TEXT |  | `` |  |
| `p2_name` | TEXT |  | `` |  |
| `chat_id` | INTEGER |  | `` |  |
| `message_id` | INTEGER |  | `` |  |
| `status` | TEXT |  | `'pending'` |  |
| `settings` | TEXT |  | `'{}'` |  |
| `battle_state` | TEXT |  | `'{}'` |  |
| `created_at` | INTEGER |  | `` |  |
| `battle_photo_id` | TEXT |  | `` |  |
| `battle_type` | TEXT |  | `'ro'` |  |

### trade_sessions (8 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `trade_id` | TEXT |  | `` | YES |
| `initiator_id` | INTEGER | YES | `` |  |
| `target_id` | INTEGER | YES | `` |  |
| `pokemon_1` | INTEGER |  | `` |  |
| `pokemon_2` | INTEGER |  | `` |  |
| `initiator_accepted` | INTEGER |  | `0` |  |
| `target_accepted` | INTEGER |  | `0` |  |
| `created_at` | INTEGER | YES | `` |  |

### user_buffs (4 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |
| `expcharm_until` | INTEGER |  | `0` |  |
| `shinyspray_until` | INTEGER |  | `0` |  |
| `shiny_serum_until` | INTEGER |  | `0` |  |

### user_chapters (5 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |
| `chapter` | INTEGER |  | `1` |  |
| `stage` | INTEGER |  | `1` |  |
| `max_stage` | INTEGER |  | `7` |  |
| `last_reset` | INTEGER |  | `0` |  |

### user_crates (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER | YES | `` | YES |
| `crate_key` | TEXT | YES | `` | YES |
| `qty` | INTEGER |  | `0` |  |

### user_eggs (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER | YES | `` | YES |
| `egg_key` | TEXT | YES | `` | YES |
| `qty` | INTEGER |  | `0` |  |

### user_ever_rewards (4 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `kind` | TEXT | YES | `` | YES |
| `user_id` | INTEGER | YES | `` | YES |
| `a` | INTEGER |  | `0` | YES |
| `b` | INTEGER |  | `0` | YES |

### user_gmax_orbs (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER | YES | `` | YES |
| `orb_name` | TEXT | YES | `` | YES |
| `qty` | INTEGER |  | `0` |  |

### user_guardians (5 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER | YES | `` | YES |
| `guardian_id` | INTEGER | YES | `` | YES |
| `level` | INTEGER |  | `1` |  |
| `exp` | INTEGER |  | `0` |  |
| `obtained_at` | INTEGER |  | `` |  |

### user_gym_stages (4 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER | YES | `` | YES |
| `gym_id` | INTEGER | YES | `` | YES |
| `stage` | INTEGER | YES | `` | YES |
| `cleared_at` | INTEGER | YES | `` |  |

### user_gyms (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER | YES | `` | YES |
| `gym_id` | INTEGER | YES | `` | YES |
| `cleared_at` | INTEGER | YES | `` |  |

### user_hm_moves (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER | YES | `` | YES |
| `move_num` | INTEGER | YES | `` | YES |
| `qty` | INTEGER |  | `0` |  |

### user_incubator (4 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |
| `egg_key` | TEXT |  | `` |  |
| `started_at` | INTEGER |  | `` |  |
| `ready_at` | INTEGER |  | `` |  |

### user_pokemon (34 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `id` | INTEGER |  | `` | YES |
| `user_id` | INTEGER |  | `` |  |
| `pokemon_id` | TEXT |  | `` |  |
| `pokemon_name` | TEXT |  | `` |  |
| `level` | INTEGER |  | `` |  |
| `exp` | INTEGER |  | `0` |  |
| `nature` | TEXT |  | `` |  |
| `iv_hp` | INTEGER |  | `` |  |
| `iv_atk` | INTEGER |  | `` |  |
| `iv_def` | INTEGER |  | `` |  |
| `iv_spa` | INTEGER |  | `` |  |
| `iv_spd` | INTEGER |  | `` |  |
| `iv_spe` | INTEGER |  | `` |  |
| `ev_hp` | INTEGER |  | `0` |  |
| `ev_atk` | INTEGER |  | `0` |  |
| `ev_def` | INTEGER |  | `0` |  |
| `ev_spa` | INTEGER |  | `0` |  |
| `ev_spd` | INTEGER |  | `0` |  |
| `ev_spe` | INTEGER |  | `0` |  |
| `moves` | TEXT |  | `` |  |
| `is_active` | INTEGER |  | `0` |  |
| `caught_at` | INTEGER |  | `0` |  |
| `shiny` | INTEGER |  | `0` |  |
| `custom_artwork` | TEXT |  | `''` |  |
| `special_tag` | TEXT |  | `''` |  |
| `custom_image_file_id` | TEXT |  | `''` |  |
| `boosted_stats` | TEXT |  | `'[]'` |  |
| `pokemon_bond` | INTEGER |  | `0` |  |
| `in_camp` | INTEGER |  | `0` |  |
| `camp_start_time` | INTEGER |  | `0` |  |
| `camp_end_time` | INTEGER |  | `0` |  |
| `is_favorite` | INTEGER |  | `0` |  |
| `nickname` | TEXT |  | `''` |  |
| `fake_stats` | INTEGER |  | `0` |  |

### user_quests (5 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER | YES | `` | YES |
| `day` | TEXT | YES | `` | YES |
| `quest_key` | TEXT | YES | `` | YES |
| `progress` | INTEGER |  | `0` |  |
| `claimed` | INTEGER |  | `0` |  |

### user_settings (7 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |
| `sort_mode` | TEXT |  | `'level'` |  |
| `sort_order` | TEXT |  | `'desc'` |  |
| `display_mode` | TEXT |  | `'nature'` |  |
| `show_numbering` | INTEGER |  | `1` |  |
| `nc_default_settings` | TEXT |  | `'{}'` |  |
| `rc_default_settings` | TEXT |  | `` |  |

### user_squads (5 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `id` | INTEGER |  | `` | YES |
| `user_id` | INTEGER |  | `` |  |
| `team_name` | TEXT |  | `` |  |
| `pokemon_ids` | TEXT |  | `'[]'` |  |
| `is_active` | INTEGER |  | `0` |  |

### user_stones (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER | YES | `` | YES |
| `stone_name` | TEXT | YES | `` | YES |
| `quantity` | INTEGER |  | `0` |  |

### user_tms (4 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER | YES | `` | YES |
| `tm_number` | INTEGER | YES | `` | YES |
| `move_name` | TEXT | YES | `` |  |
| `quantity` | INTEGER |  | `1` |  |

### user_tutor_moves (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER | YES | `` | YES |
| `move_num` | INTEGER | YES | `` | YES |
| `qty` | INTEGER |  | `0` |  |

### users (107 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER |  | `` | YES |
| `username` | TEXT |  | `` |  |
| `trainer_name` | TEXT |  | `` |  |
| `starter` | TEXT |  | `` |  |
| `starter_level` | INTEGER |  | `5` |  |
| `pokeballs` | INTEGER |  | `0` |  |
| `rorupee` | INTEGER |  | `` |  |
| `beginner_crate` | INTEGER |  | `` |  |
| `current_region` | TEXT |  | `'Kanto'` |  |
| `exp` | INTEGER |  | `0` |  |
| `candy` | INTEGER |  | `0` |  |
| `vitamin` | INTEGER |  | `0` |  |
| `boost` | INTEGER |  | `0` |  |
| `berry` | INTEGER |  | `0` |  |
| `greatballs` | INTEGER |  | `0` |  |
| `ultraballs` | INTEGER |  | `0` |  |
| `active_pokemon_id` | INTEGER |  | `0` |  |
| `repeatballs` | INTEGER |  | `0` |  |
| `nestballs` | INTEGER |  | `0` |  |
| `duskballs` | INTEGER |  | `0` |  |
| `master_ball` | INTEGER |  | `0` |  |
| `quickballs` | INTEGER |  | `0` |  |
| `netballs` | INTEGER |  | `0` |  |
| `levelballs` | INTEGER |  | `0` |  |
| `fastballs` | INTEGER |  | `0` |  |
| `beastballs` | INTEGER |  | `0` |  |
| `heavyballs` | INTEGER |  | `0` |  |
| `moonballs` | INTEGER |  | `0` |  |
| `loveballs` | INTEGER |  | `0` |  |
| `has_keystone` | INTEGER |  | `0` |  |
| `has_dynamax_band` | INTEGER |  | `0` |  |
| `last_rank_rewarded` | TEXT |  | `''` |  |
| `safari_last_cycle` | TEXT |  | `''` |  |
| `safari_daily_used` | INTEGER |  | `0` |  |
| `safari_session_active` | INTEGER |  | `0` |  |
| `safari_session_region` | TEXT |  | `''` |  |
| `safari_session_balls` | INTEGER |  | `0` |  |
| `safari_session_hunt_count` | INTEGER |  | `0` |  |
| `last_daily_claim` | TEXT |  | `''` |  |
| `daily_nr_earned` | INTEGER |  | `0` |  |
| `daily_nr_cycle` | TEXT |  | `''` |  |
| `daily_nr_limit_notified` | TEXT |  | `''` |  |
| `active_battle` | INTEGER |  | `0` |  |
| `trainer_exp` | INTEGER |  | `0` |  |
| `rank_drop_prev` | TEXT |  | `''` |  |
| `starterkit_claimed` | INTEGER |  | `0` |  |
| `referral_code` | TEXT |  | `''` |  |
| `referrer_id` | INTEGER |  | `0` |  |
| `referral_badge` | INTEGER |  | `0` |  |
| `camp_pokemon_id` | INTEGER |  | `0` |  |
| `camp_start_time` | INTEGER |  | `0` |  |
| `camp_end_time` | INTEGER |  | `0` |  |
| `camp_cooldown_end` | INTEGER |  | `0` |  |
| `camp_gift_schedule` | TEXT |  | `'[]'` |  |
| `camp_gifts_given` | INTEGER |  | `0` |  |
| `last_gift_time` | INTEGER |  | `0` |  |
| `camp_cooldown_notified` | INTEGER |  | `0` |  |
| `last_active` | INTEGER |  | `0` |  |
| `captcha_hunt_count` | INTEGER |  | `0` |  |
| `captcha_target` | INTEGER |  | `0` |  |
| `captcha_active` | INTEGER |  | `0` |  |
| `captcha_correct_slot` | INTEGER |  | `0` |  |
| `captcha_attempts_left` | INTEGER |  | `0` |  |
| `captcha_started_at` | INTEGER |  | `0` |  |
| `captcha_chat_id` | INTEGER |  | `0` |  |
| `captcha_message_id` | INTEGER |  | `0` |  |
| `challenge_battles` | INTEGER |  | `0` |  |
| `challenge_wins` | INTEGER |  | `0` |  |
| `randomclash_battles` | INTEGER |  | `0` |  |
| `randomclash_wins` | INTEGER |  | `0` |  |
| `joined_at` | INTEGER |  | `0` |  |
| `eternalballs` | INTEGER |  | `0` |  |
| `celestialballs` | INTEGER |  | `0` |  |
| `mythicballs` | INTEGER |  | `0` |  |
| `primordialballs` | INTEGER |  | `0` |  |
| `expcharm` | INTEGER |  | `0` |  |
| `shinyspray` | INTEGER |  | `0` |  |
| `revive` | INTEGER |  | `0` |  |
| `gym_hunt_progress` | INTEGER |  | `0` |  |
| `gym_last_reset` | INTEGER |  | `0` |  |
| `glacier_crystals` | INTEGER |  | `0` |  |
| `total_crystals_earned` | INTEGER |  | `0` |  |
| `lifetime_event_crystals` | INTEGER |  | `0` |  |
| `wild_kills_catches` | INTEGER |  | `0` |  |
| `gacha_pulls` | INTEGER |  | `0` |  |
| `frost_catches` | INTEGER |  | `0` |  |
| `ice_frost_catches` | INTEGER |  | `0` |  |
| `battles_won` | INTEGER |  | `0` |  |
| `qualified_referrals` | INTEGER |  | `0` |  |
| `winter_title` | TEXT |  | `''` |  |
| `winter_ref_paid` | INTEGER |  | `0` |  |
| `winter_last_cycle` | INTEGER |  | `-1` |  |
| `tower_floor` | INTEGER |  | `1` |  |
| `tower_highest_floor` | INTEGER |  | `0` |  |
| `tower_tokens` | INTEGER |  | `0` |  |
| `tower_team_hp` | INTEGER |  | `100` |  |
| `tower_title` | TEXT |  | `''` |  |
| `eg_title` | TEXT |  | `''` |  |
| `safari_session_legendary_seen` | INTEGER |  | `0` |  |
| `safari_session_shiny_seen` | INTEGER |  | `0` |  |
| `tower_runs` | INTEGER |  | `0` |  |
| `tower_run_window` | INTEGER |  | `0` |  |
| `wboss_runs` | INTEGER |  | `0` |  |
| `wboss_run_window` | INTEGER |  | `0` |  |
| `guardian_tokens` | INTEGER |  | `0` |  |
| `gym_override` | INTEGER |  | `0` |  |
| `active_title` | TEXT |  | `''` |  |

### weekly_tm_purchases (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER | YES | `` | YES |
| `week_number` | TEXT | YES | `` | YES |
| `tm_number` | INTEGER | YES | `` | YES |

### winter_boss_damage (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER | YES | `` | YES |
| `serial` | INTEGER | YES | `` | YES |
| `damage` | INTEGER |  | `0` |  |

### winter_items (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER | YES | `` | YES |
| `item` | TEXT | YES | `` | YES |
| `qty` | INTEGER |  | `0` |  |

### winter_meta (2 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `key` | TEXT |  | `` | YES |
| `value` | TEXT |  | `` |  |

### winter_mission_claims (3 columns)

| Column | Type | Not Null | Default | Primary Key |
|---|---|---|---|---|
| `user_id` | INTEGER | YES | `` | YES |
| `mission_id` | TEXT | YES | `` | YES |
| `claimed_at` | INTEGER | YES | `` |  |
