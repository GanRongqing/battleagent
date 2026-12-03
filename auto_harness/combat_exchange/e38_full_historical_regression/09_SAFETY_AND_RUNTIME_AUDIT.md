# 09 — SAFETY & RUNTIME AUDIT
- **White USV AREA_OUT = 0 and White UAV AREA_OUT = 0 across all 66 scenarios** (engine AREA_TRACE: batch-1 shows
  only 142 Black removals; batches 2/3 produced no events). No coordinate-frame error recurred (the E29/E30
  scenario-agnostic safety held on every map: W2 rectangle, scale octagon, external).
- Safety `unexpected_rewrites = 0` (E31-verified counters; safety source unchanged).
- Runtime: batch-1 (34 episodes, workers=3) wall 5750.9 s; batch-2 (16, workers=2) 5235.5 s; batch-3 (16, workers=2)
  6320.7 s. L3 (120 platforms) completed normally. Per-episode wall not recorded in batch mode → NOT_MEASURED.
- All 66 episodes reached a valid terminal state (66/66 valid); no infra failure required a rerun in this epoch.
