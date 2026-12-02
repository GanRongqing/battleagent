# 02 — STATISTICS AUDIT (P0)
- White initial USV total = **212** (15×7 + 10×4 + 12 + 23 + 10×2 + 12) ✓ matches expected.
- White initial UAV total = **211** (15×7 + 10×4 + 12 + 22 + 10×2 + 12) ✓.
- Black killed = 367, White USV lost = 43, White UAV lost = 33 (from per-scenario results).
- **E34 breach total corrected: 34 (not 35)** — recount of E34 terminal reasons
  (F01 2,F02 1,F03 10,F04 1,F05 1,F06 1,F07 1,F08 1,F09 3,F10 0,F11 4,F12 7,F13 0,F14 1,F15 1,F16 0 = 34).
  The "35" in the E36 comparison doc was an arithmetic error; corrected here.
- **Equal UAV/USV losses (11/16) investigated**: the judge counts `white_ship_killed` (Ship) and `white_uav_killed`
  (Plane) via independent `isinstance` branches — NOT a copy bug. Independent recount of M01 from the game log:
  USV deaths {white_usv4, white_usv13}, UAV deaths {white_uav4, white_uav13} — judge counters match exactly.
  The equality is **co-location correlation**: paired UAV_i is co-located with home USV_i and dies in the same
  engagement. VERIFIED.
