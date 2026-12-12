# AA periodic observation and certificate checkpoint / 周期観測と証明段階の記録

2026-12-10 JST. Research object: Adaptive Address (AA), specifically selection of subsequent observation axes from retained structural information of a single unknown integer. This record preserves the December 10 checkpoint without replacing AA by a factorization algorithm.

## Fourier distinction
A static inspection of seven public Python/JavaScript source files at parent commit d2c74dd4a74def9a691cf98f0cfbd5ca6b04bafc and five recovered local reproduction archives found no explicit Fourier/DFT/FFT implementation or invocation in the inspected source files. The phase-interference and common-witness stages instead use exact modular conditions, phase-support masks, bounded joint feasibility and adaptive Select. A periodic support mask is not itself a Fourier transform. No Fourier-specific performance contribution is claimed.

## Recovered evidence (published archives are linked)
| Archive | SHA-256 | Source files inspected |
|---|---|---:|
| aa_phase_interference_reproduce.zip | b913e42ffe368392a2d29e31b80b547040d605e6d51462f49c662ad04e0c6527 | 53 |
| aa_joint_fast_reproduce.zip | 933a1dbebd34ae5eaf961efcf1867be839969bd3801251596603022a122a57bd | 61 |
| AA_cf_select_42.zip | b4305b6df8d9c8a83e180c17c9e56b89c38f662f1b14a0ce58a8b3bee6020ce6 | 63 |
| AA_transfer_10_12.zip | 17eaaf1fd8d49b9b8cc23e632658c691ee222b171d1826cf7dc8043f35c609fd | 65 |
| [AA_prime_certificates.zip](../../archives/AA_prime_certificates.zip) | 99d2bf38a12dd01651411451d8a1dcfe18e598a071cfbf4210489c4d482feefe | 66 |

Archives overlap and inherit prior stages. Counts are not independent experiments. The latest archive includes certificate_bench.py, transfer.py, certificate_results.json, transfer_results.json and instructions. README_CERT.txt specifies Python 3.12-compatible execution with SymPy 1.14.0 for reference/audit; run python certificate_bench.py with assertions enabled.

## Saved checkpoint and independent output check
- 15-digit cohort: 95/100 complete, 658 returned nontrivial factor pairs across all 100; 16 additional proof records.
- 10-digit transfer: 73 inherited unresolved inputs, 73 complete; 1,367 pairs.
- 12-digit transfer: 312 inherited unresolved inputs, 312 complete; 2,811 pairs.
- On December 10, independently recomputed reference divisor pairs using SymPy in a separate environment for all 485 saved rows above: zero wrong returned pairs or incomplete outputs marked complete. The full solver was not rerun in this audit; predecessor 10/12-digit certificates were not separately re-audited here. The archived certificate script checks all 500 inputs per cohort against reference outputs.
- The archived proof stage uses Pocklington certificates, with trial division of the auxiliary predecessor n-1 where necessary, in addition to AA observation and continued-fraction/recursive routes. The proof stage is not an AA-only mathematical theorem.
- Saved cold-input benchmark, 20 sampled inputs per digit length, four alternating trials, sum of per-input median milliseconds (AA vs SymPy): 10 digits 21.761 vs 1.166; 12 digits 20.413 vs 5.373; 15 digits 156.114 vs 7.941. All 20 outputs available per cohort and checked equal in the archived run. No overall speed advantage demonstrated.

## Next test
Compare existing exact phase-support Select against spectral-assisted Select on identical unresolved inputs, candidate axes, observation budgets and exact verifier. Charge construction, transform, memory and verification costs; preserve every valid candidate and all existing evidence. A spectral score is an observation-selection aid, not a certificate. Exact joint support remains authoritative; retain the existing method if spectral preparation does not pay for itself. The prospective test is not a completed result.

This is a checkpoint and audit note, not a public reproduction package. Upload of original archives and an independent full solver rerun remain outstanding.
