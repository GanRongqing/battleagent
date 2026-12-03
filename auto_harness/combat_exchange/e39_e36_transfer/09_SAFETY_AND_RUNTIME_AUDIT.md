# 09 — SAFETY & RUNTIME AUDIT
- **White USV AREA_OUT = 0 and White UAV AREA_OUT = 0** in all E39 runs (engine AREA_TRACE: batch-1 shows only 139
  Black removals; batch-2 no events). The scenario-agnostic safety held on W2 rectangle and the scale octagon.
- Safety unexpected rewrites = 0 (safety source unchanged).
- Runtime: batch-1 (18 episodes, workers=2) wall 5106.5 s; batch-2 (6) 2595.4 s. L3 (120 platforms) completed
  normally. Per-episode wall not recorded in batch mode → NOT_MEASURED.
- 24/24 episodes valid (18 main + 6 radar30); no infra rerun needed.
