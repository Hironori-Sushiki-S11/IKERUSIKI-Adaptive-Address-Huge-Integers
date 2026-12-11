# 25/30-digit scaling pilot — retained information and lightweight Select
2026-12-11 JST. This pilot follows the externally reproduced 20-digit E2E benchmark (Actions run 48707905403: 100/100, AA 1.665 s, SymPy 4.514 s).

New seed 2026121100+digits; ten inputs per layer and digit length (80 inputs, 160 solver runs). Original E2E solver vs lightweight prefix-width Select. Same N, relation depth 8192, eligible prime prefix widths 24/32/40, fallback depth 65536, proof auxiliary cap 1000001. The adaptive arm ranks the same widths using the first 512 retained observations: (square remainder events + repeated residual-cofactor events)/width. All three widths remain available. This is a width-order heuristic, not autonomous new-axis generation. SymPy is used for generation and reference prime checks only; generated factors are not passed to the solver. All certificates, products, returned prime subsets and complete factor pairs checked. One run per arm per input, alternating order.

| Digits | Mixed | Prime | Asymmetric | Balanced | Complete (both arms) | Partial (both) | Fixed ms | Light ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|25|8/10|7/10|1/10|0/10|16/40|2|3944.672|4008.118|
|30|4/10|6/10|0/10|0/10|10/40|6|4693.480|4785.730|

Zero observed wrong outputs. Pilot score preparation totals 71.049 and 77.370 ms. No net improvement in completion or time. At width 40, 25-digit balanced inputs generated 145 relation events and 25 zero-parity dependencies without nontrivial factor hits; 30-digit asymmetric/balanced generated only 8/4 relation events, zero dependencies. Events are not independent rank counts. These are bounded pilot results, not general impossibility. Next: distinguish relation scarcity from trivial dependencies, reuse reductions across widths and select new observations by evidence gain per cost. No equal-output SymPy timing claim at 25/30 digits.

Reproduction ZIP AA_25_30_scaling_pilot.zip (34038 bytes, SHA-256 5a7e634eda29dde06c494e88ad9fc67338890f35c36a21b485f4b31997015161). Contains script, results, log and instructions; requires the public AA_20digit_e2e_reproduce.zip source. ZIP not yet uploaded; no external CI for this pilot yet.
