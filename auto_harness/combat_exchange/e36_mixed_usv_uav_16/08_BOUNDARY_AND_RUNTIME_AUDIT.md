# 08 — BOUNDARY & RUNTIME AUDIT
- Safety: all **16 valid episodes** `available=True`, `unexpected_rewrites=0`; rewrites are preventive_buffer only
  (UAVs/USVs near boundary). **PASS**
- Engine AREA_TRACE: **no events** → **White USV AREA_OUT=0, White UAV AREA_OUT=0, Black=0**. **PASS**
- Runtime: first batch (M01–M11) + rerun (M12–M16, wall 1907.7 s for 5). The first runner invocation died after M11
  (no completion line; cause not an OOM — memory ample); M12–M16 rerun cleanly. The rerun is recorded; M01–M11
  results are from the first invocation (deterministic, same config). Per-episode wall not recorded in batch →
  NOT_MEASURED per episode.
