# 03 — INITIALIZATION VALIDATION
- E39-W2 builds: 15 USV + 15 UAV vs 30 Black (verified in-process); UAV `is_at_home=False` (airborne, E36 style),
  `home_unit`/`ship_home` assigned (env `HSYSTEM_UAV_HOME_ASSIGN=1`), NOT in `ship.planes`, radar/battery on at t0,
  RTB capable. Same as the E37-audited airborne state.
- S/L: scenario_builder now applies the same env-gated home-assign (added behavior-neutrally; default off → E38
  unaffected). S/L UAVs were already airborne; home-assign adds the E36 RTB linkage.
- All initial positions inside the operational polygon; no overlap; area-legal (White AREA_OUT=0 in all runs).
- Absolute W2 coordinates NOT hardcoded onto other maps (each scenario uses its own builder/area).
