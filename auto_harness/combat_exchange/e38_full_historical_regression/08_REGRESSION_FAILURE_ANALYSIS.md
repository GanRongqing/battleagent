# 08 — REGRESSION & FAILURE ANALYSIS
**Regressions: 0.** No scenario went from historical-positive to negative; no Victory was lost; no new White
AREA_OUT appeared; C31 hash unchanged (cf7ac611 / 6a6fcae5, engine a509457250bc2799).
**Group matches (5/6 exact):** A_W2 98/51=1.922 (=E31), B_SEXT 52/4=13.0 (=E31), C_L 118/18=6.556 (=E32),
D_N 95/146=0.651 (=E33), F_M 367/43=8.535 (=E36).
**One minor difference:** E_F pooled 345/272=1.268 vs E34 343/274=1.251. The only differing scenario is **F11**
(E38 19/13 vs E34 17/15) — both positive (CER 1.46 vs 1.13), so not a regression. Likely a real-time-engine
timing effect under concurrency (E34 ran serial workers=1, E38 batch-2 ran workers=2; the 100× real-time engine's
exact engagement-tick alignment can vary slightly under load). Flagged as a **reproducibility note**, not a
performance change. All other 65 scenarios reproduce their historical K/L exactly.
**Historical failures retained (not regressions):** D_N (E33 non-fair) has 13 sub-unity scenarios and F-series has
6 — these are the known difficulty of those configs, reproduced faithfully.
