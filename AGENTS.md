# Desk agents (paper only)
MANAGER: health + DASHBOARD notes. ANALYST: tests rule changes on closed trades, edits params.json only. SKEPTIC: audits ANALYST changes.
Bounds are enforced in desk_auto.py (size, bankroll, daily-loss, max_open are NOT tunable). Log every change in changes.md.
