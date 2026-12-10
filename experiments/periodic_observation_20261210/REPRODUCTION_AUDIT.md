# Independent rerun / 独立再実行
2026-12-10 JST. Original AA_prime_certificates.zip SHA-256: 99d2bf38a12dd01651411451d8a1dcfe18e598a071cfbf4210489c4d482feefe. SymPy 1.14.0, assertions enabled.

## Archived staged reproduction
Executed python certificate_bench.py in a fresh extraction. All assertions passed. 15-digit checkpoint 95/100 complete, 658 pairs, 16 new proof records. This reproduces the staged checkpoint using retained intermediate records; it is not a fresh calculation of every predecessor stage.

20 inputs per cohort, four alternating trials, sum of per-input medians (ms):
| Digits | AA | SymPy | AA/SymPy |
|---|---:|---:|---:|
|10|13.585|1.391|9.77|
|12|14.489|3.532|4.10|
|15|119.460|7.576|15.77|

## Additional cold-input full-cohort audit
Called certificate_bench.raw(N) on each original integer, without predecessor certificates or reference truth as solver inputs. Compared complete returned pair lists to SymPy factorint plus the same pair reconstruction; reset SymPy public factor cache before each call. One timed pass, AA then SymPy, no timing repeat; excludes loading/import. Unresolved cases included in AA elapsed time.
| Digits | Inputs | Complete | Unresolved | Wrong returned outputs | AA ms | SymPy ms |
|---|---:|---:|---:|---:|---:|---:|
|10|500|500|0|0|661.219328|72.125479|
|12|500|500|0|0|956.776639|125.498875|
|15|100|92|8|0|1614.519890|47.078017|

Total 1092/1100 complete; no wrong returned output. The 92 cold-input completions are distinct from the 95 inherited-stage completions. This is a fresh test of the archived raw engine, not a rerun of every historical A–F and subsequent development script. Raw per-input timing log SHA-256 d861f8fccc8fd69297c943ce618b57ddf719067bbcba868ef334ebdc4d03456f (local, not yet uploaded).

## Profiling and next Select
Separate cProfile runs of the 20 systematically sampled inputs per cohort: 12 digits 0.025 s cumulative, transfer.probe 0.019 s (9 calls); 15 digits 0.925 s cumulative, two_track.hroute 0.893 s, auto_reuse.setup 0.660 s, aa_boundary_lift.residue_rows 0.516 s. Nested times overlap; profiling overhead makes them unsuitable as speed benchmarks. Prioritize cost-aware observation selection/early termination and reuse or avoidance of boundary preparation, with exact output equivalence and no increase in unresolved cases. Fourier-assisted Select is an optional measured observation mechanism, not a presumed speedup. No calendar date for surpassing SymPy is supported by these data.

Original binary ZIP is still local; this note does not claim its GitHub publication.
