# Streaming Select — retained state and observation cost

2026-12-10 JST. Research objective: AA autonomously selects subsequent observations from retained information. This experiment changes the scheduling of an existing continued-fraction observation route, not its mathematical evidence or a claim of a new factoring theorem.

## Method
Archive: [AA_prime_certificates.zip](../../archives/AA_prime_certificates.zip) (SHA-256 99d2bf38a12dd01651411451d8a1dcfe18e598a071cfbf4210489c4d482feefe).
Use Python 3 and SymPy 1.14.0. Extract archive, copy stream_select_audit.py into the extracted root, run python stream_select_audit.py. The script uses original raw(N) with only probe replaced. It preserves initial 256-step selection, then tests subsequent selected observations as the recurrence state is generated and stops at the first exact nontrivial hit, returning it to recursive identification. Compare with original 4096-step batch. Alternate AA arm order per input; one timed pass, same reference pair reconstruction, reset SymPy factor cache. Reference not passed into solver. No Fourier transform used.

| Digits / count | Batch transitions | Stream transitions | Batch ms | Stream ms | SymPy ms | Complete both | Wrong both | Lost / gained |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|10 / 500|688128|77668|511.000|223.019|61.420|500|0|0 / 0|
|12 / 500|1028096|172822|823.481|580.328|104.607|500|0|0 / 0|
|15 / 100|344064|115020|1627.347|1348.218|41.672|92|0|0 / 0|

Total 1092/1100 complete in both arms; eight unresolved. The exact factor witness is validated by downstream output comparison. Timing is a single local pass, not an independent external benchmark. No speed superiority over SymPy. Results do not establish that early exit is safe for completeness on all inputs; retain original batch fallback when needed in future tests.

## Bounded scaling control
Seed 20261210; generate ten distinct-prime products per decimal length, both prime factors sampled with half the target decimal length, and retain products of the requested length. Test only streaming CF probe, not complete AA, with maximum 4096 transitions per input. Factor values used to construct synthetic test inputs are not passed to probe.

| Digits | Inputs | Nontrivial hits | Transitions |
|---|---:|---:|---:|
|20|10|0|40960|
|30|10|0|40960|
|40|10|0|40960|
|50|10|0|40960|
|70|10|0|40960|

The scheduling improvement reduces wasted work after useful evidence is found, but does not generate new evidence where this observation family has no hits. The next task is to identify reusable structural information that informs a new observation direction before expensive preparation, rather than merely extend the fixed horizon. These finite controls neither demonstrate general 70-digit identification nor establish its impossibility.

Local log hashes: aa_stream_select_results.json e70523b6e752fae8fdae3202ccd5021413fa35c4178a60a953381bedd01a025e; aa_stream_scaling_results.json cc4420d2f88f2332782a635ca3e8e5a3d1d1850de128d278a7556143a01b55ac. Logs not uploaded in this commit. Reproducer adjusts output paths to extracted root and combines the two locally executed tests. Independent CI rerun not yet performed for this experiment.
