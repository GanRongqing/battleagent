# 02 — PLATFORM INITIALIZATION AUDIT (E36)
Fixed the two scenario-config gaps flagged in the task:
1. `red_formation` had no mixed USV+UAV mode → added `mixed_<N>_<M>` (USV line x=60km, UAV line x=90km; additive,
   existing modes unchanged). M13 uses 23 USV + 22 UAV (1-UAV-per-USV hangar respected: M≤N).
2. `make_starter` opened UAV batteries but did not assign homes → added an **env-gated** (`HSYSTEM_UAV_HOME_ASSIGN=1`)
   1:1 UAV→USV home assignment in `build_simulation` (uav.home_unit + ship_home + motor.set_ref_unit). W2/E34 (unset /
   0 UAVs) are unaffected.
In-process build audit (M01/M08/M13, VERIFIED): exact counts (M13 = 23 USV + 22 UAV vs 45 Black = 90 platforms);
all UAVs have home_unit == their paired USV; all units inside the area polygon; no overlap; battery on via starter.
C31 can issue takeoff/fly/land via legal actions (same AEW platform as W2; no new sensor/weapon).
