# 20-digit end-to-end AA benchmark / 初期入力からの一気通貫

2026-12-11 JST. Research object: Adaptive Address (AA), retained-information reuse, selection and address updating. The measured application is complete factor-pair recovery with prime certificates.

## Fresh input results
100 original 20-digit inputs regenerated with seed 2026121020, identical to prior four-layer cohort. Three alternating per-input trials, sum of per-input median times. No prior answer records passed to the solver. All 300 AA runs complete and all prime multisets and factor pairs agree with SymPy 1.14.0.

| Cohort | Complete | Top-level certificates per pass | AA ms | SymPy ms |
|---|---:|---:|---:|---:|
| Mixed |30/30|90|284.516781|21.169283|
| Prime |10/10|10|209.805119|2.969995|
| Asymmetric |30/30|60|529.687089|57.722741|
| Balanced |30/30|60|561.101631|2992.446744|
| Total |100/100|220|1585.110620|3074.308763|

No wrong output. Ratio SymPy/AA = 1.94 on this cohort, balanced layer = 5.33. AA slower on the other three layers. AA timing includes certificates, exact checks and output pair construction; SymPy timing includes factorint and the same pair construction, but does not produce equivalent explicit prime certificates. SymPy factor cache cleared per call. Reference audit excluded from timed sections. This is not general algorithmic superiority.

Method: adaptive group coverage to 512, recursive Pocklington and Lucas rank certificates (auxiliary n-1/n+1 trial axes bounded at 1,000,001), followed by CFRAC relation reuse and parity dependency/equal cofactor pairing. The same 8192 observations reused for fixed eligible prime-axis widths 24, 32, 40. First trial totals: 86 hits at width 24, 3 at 32, 1 at 40 across recursive components. Direct-observation fallback 65536 exists but unused. No wall-clock timeout. Existing CFRAC algebra, not a new factoring theorem. Fixed width schedule is not autonomous Select.

Stage median sums in ms: group 1.179, proof 264.009, observation generation 440.089, fixed axis choice 6.350, relation reduction 833.563, output 1.522. Median sums need not add to total. Next research direction: compare cost-aware rank/evidence gain from retained pilot observations against fixed controls on held-out inputs; 25/30-digit scaling remains untested.

## Archive and audit
[AA_20digit_e2e_reproduce.zip](../../archives/AA_20digit_e2e_reproduce.zip), 208242 bytes, 79 entries.
SHA-256: 5941785abf30e490246e952dbf5b6351c68c381c44409d066e4ea9e7051e224b

Includes self-contained Python sources, saved three-trial benchmark, separate source-only fresh extraction one-pass benchmark, verifier, logs and README. Source-only extraction completed 100/100 (AA 1570.918 ms, SymPy 2993.801 ms). Saved-output audit of both runs passed: 400 input trials and 880 top-level certificate records, including repeated trial records and small prime certificates, zero wrong. No predecessor result data was needed for execution.

The archive workflow is configured to verify archive hash, audit saved results and perform fresh three-trial execution. Timings are not required to match; correctness assertions are required. External CI and third-party review have not yet been completed for this new package.
