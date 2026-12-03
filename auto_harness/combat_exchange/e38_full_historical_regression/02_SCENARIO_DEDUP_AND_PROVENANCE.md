# 02 — SCENARIO DEDUP & PROVENANCE
- C31 (`agent_hybrid_c31.py` sha `cf7ac611dba48c99`, `scenario_agnostic_safety.py` sha `6a6fcae54f7c2a7f`)
  is **unchanged since E31** (git log: last touched E30/E31). Engine hash `a509457250bc2799` throughout.
  => All prior C31 results (E30/E31 W2 & S/EXT, E32 L, E33 N, E34 F, E36 M, E35 B/C, E37 carrier) are **current-C31**.
- Independence is by **actual build config**, not directory name: W2 (route plans, White 20+10), S/EXT (builder
  scale, straight_west/random_waypoint/external), L (builder large random_waypoint), N/F/M (the 16-route family
  with different White composition). N/F/M share Black routes but differ in White USV/UAV/radar → distinct configs.
- E35 B/C and E37 carrier are **reused** (already run with current C31, identical config/hash) rather than re-run.
- LEGACY (early 测试用例1, multi-seed random-waypoint, V5, B0/B3 opponent experiments) require old agents/engines
  or missing files → marked LEGACY_INCOMPATIBLE; historical results retained, not re-reported as C31.
