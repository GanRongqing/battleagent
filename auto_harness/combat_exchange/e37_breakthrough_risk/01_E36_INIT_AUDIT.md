# 01 — E36 UAV INITIALIZATION AUDIT (P0)
Method: built E36-路线01 in-process and inspected actual engine state (not just config fields).
**E36 = AIRBORNE pre-deployment** (same pattern as W2):
- UAV `is_at_home = False` (airborne), position x≈60 km (co-located with the USV line, NOT a forward x=90 km post).
- `home_unit` = paired USV, `ship_home` = paired USV name (set by the env-gated init adapter `HSYSTEM_UAV_HOME_ASSIGN=1`).
- NOT in any `ship.planes` (standalone AEW) → mother-ship death does NOT kill the UAV (no carried-plane mechanism).
- radar `is_on=False` and battery `is_on=False` at build; both turned on by the starter at t=0 (`turn_on_radars`,
  `uavbattery.turn_on`). First enemy detection at 02:13–02:34 confirms radar works in the real run.
- `put_uav_in_ship` (the carrier flow) exists but was NOT used for E36; E36 uses direct home assignment.
**Battery/RTB (VERIFIED from M01 game log):** airborne white_uav1 battery drains 92.8%→13.6% (06:00)→2.45% (06:56),
then `is_at_usv=True` (returned to home ship and recharges to 3.78%) → **airborne UAVs RTB and survive**.
Conclusion: E36 airborne init is a legitimate configuration (UAVs fly, detect, RTB, recharge). It is an
**airborne pre-deployment**, which confers an early-recon advantage; we therefore also built a standard
ship-borne control (`E37_CARRIER`).
