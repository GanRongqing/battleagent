# 03 — E36_AIRBORNE vs E37_CARRIER (control)
E37_CARRIER = standard ship-borne flow (`put_uav_in_ship`: UAV in hangar, `is_at_home=True`, in `ship.planes`;
agent launches via `cmd_uav_takeoff`). Same 16 scenarios, seed 43001, C31 frozen.
| metric | E36_AIRBORNE | E37_CARRIER |
|---|---:|---:|
| positive (CER>1) | 16/16 | 16/16 |
| pooled CER | **8.53 (367/43)** | **4.76 (276/58)** |
| Victory | 7/16 | 2/16 |
| White USV lost | 43 | 58 |
| White UAV lost | **33** | **189** |
| total breaches | 18 | 60 |
**Finding:** the carrier version is much worse, driven by **mass UAV battery death**: in M01 all 15 carrier UAVs
died at **06:57 (25020 s)** at x≈364 km (eastern boundary) of battery exhaustion. The engine `take_off` sets
`ship_home=None` on launch, and although the agent re-derives recovery = nearest USV, the carrier UAVs tether to
the boundary (fleet-front+30 km) and cannot get back before the 25000 s battery limit → they die. Airborne UAVs
(same drain) RTB in time because they start co-located with the fleet and reach home. So the airborne advantage is
partly a **deployment/RTB-mechanics** effect, not purely composition. This is reported honestly; the carrier flow
as implemented is not a clean like-for-like (RTB is impaired).
