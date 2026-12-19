
- 2026-12-19: Once >=30 closed trades exist, split chronologically (older 50% fit / newer 50% validate) and compute net P&L by exit reason (tp/sl/time/rug). Test whether tightening min_liq or min_buy_ratio removes the worst-losing exit-reason bucket, using only entries' gate-time features (liq0), costs included.
