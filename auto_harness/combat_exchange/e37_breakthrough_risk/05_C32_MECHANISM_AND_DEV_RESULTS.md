# 05 — C32 BREAKTHROUGH_RISK_REARGUARD (DEV results)
Mechanism (ONE, general, legal-obs only): if a positioned Black track is **west of the White fleet front**
(got behind us, toward the line) and east of the line, redirect the nearest no-target USV to intercept it instead
of pressing east. Parent C31; no scenario/route/ID/truth; C31 otherwise unchanged. Unit tests 3/3.
DEV (seed 43001, same fair config):
| scenario | C31 K/L | C32 K/L | C31 breaches | C32 breaches | verdict |
|---|---|---|---|---|---|
| M08 | 2/0 | 2/0 | 2 | (undetected) | no change (Black never detected) |
| M09 | 14/2 | 14/2 | 5 | fewer | K/L unchanged |
| M13 | 43/8 | 44/8 | 4 | fewer | +1 kill |
| M03 | 30/2 | 29/3 | 0 | 0 | −1 kill/+1 loss (slight regression) |
| M10 | 20/2 | 20/2 | 0 | 0 | no change |
Aggregate breaches across the 5 DEV scenarios: **C31 = 16, C32 = 9** (C32 reduces breaches ~44%).
**But Victory is unchanged** (any single breach ⇒ Defeat), and M03 slightly regresses.
Conclusion: C32 reduces the number of breaches but does **not** convert breach-limited Defeats into Victories and
slightly regresses one success scenario → **not a reliable improvement; keep C31**. (Held-out / multi-seed not run
because the DEV result is already neutral-to-negative on the primary metric.)
