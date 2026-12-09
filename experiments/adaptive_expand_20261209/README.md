# Adaptive Address — boundary reuse and anticipatory EXPAND (A–F)

2026-12-09 | Research progress report / 研究進捗報告

## Research object / 研究対象

Adaptive Address (AA) itself is the research object. The purpose is to develop identification through boundary coordinates, retained structural information, differences and their reuse, and successive observation-direction changes. Factor recovery is an application and a measurable endpoint, not the definition of AA.

単独の未知整数 N から、基数境界・構造的保有情報・差を再利用し、次の観測先を生成・選択する働きを開発する。現方向の識別活動と次の EXPAND の準備を重ね、既存の識別情報を捨てずに更新する。

This follows the December 8 [geometric-cut experiment](../geometric_cut/README.md) and the [52-to-104 identification experiment](../../README.md#results). The stages below are experimental implementations of this direction, not a claim of a new general primality or factorization theorem.

## A–F development trajectory

| Direction | Experimental mechanism |
|---|---|
| A | Boundary-derived axis generation and chained Address Update |
| B | Reciprocal boundary/interval update for p and q |
| C | Adaptive selection of an additional independent modulus |
| D | Intersection and reverse projection of retained boundary information |
| E | Implicit relation representation rather than a flat Cartesian expansion |
| F | Interval-indexed CRT jumps and D-style reverse projection on E's retained axes |

EXPAND preparation is intended to proceed while the current direction is productive. The A/B cycle test used preparation and switch-review thresholds of 15% and 5%, with an eight-stage observation horizon. These are experimental settings. Preparation preceded switching in 419/500 (10-digit) and 421/500 (12-digit) cases; mean switch stages were 3.628 and 3.684. Direction designs and candidate-generation rules were supplied by the experimenter. Full online integration of D/E/F and autonomous discovery of new direction families remain open.

## Recorded results

Same two cohorts of 500 odd integers each, 10 and 12 decimal digits. The following are recorded stage-replay results, not independent third-party reproductions.

| Metric | 10 digits | 12 digits |
|---|---:|---:|
| Reference nontrivial factor pairs (including composite divisors) | 2,517 | 3,166 |
| C: certified inputs | 97 | 0 |
| D: certified inputs | 252 | 0 |
| E: certified inputs | 306 | 82 |
| F: certified inputs | 382 | 100 |
| F: newly certified relative to E | 76 | 18 |
| F: newly certified composite / prime | 76 / 0 | 15 / 3 |
| F: newly recovered factor pairs | 351 | 25 |
| F: unresolved due to candidate count | 95 | 364 |
| F: unresolved due to query-work budget | 23 | 36 |
| Observed false exclusion, F | 0 | 0 |

A certificate here means the recorded complete nontrivial factor-pair output for a given N, including an empty output for a prime when completeness has been established. Reference-pair retention is not equivalent to recovering all reference pairs. Prior certificates are inherited in later stages; not all are independently rediscovered.

C added one modulus from 11,13,17,19, achieving aggregate additional difference-candidate reductions of 53.42% and 53.41%. D's equal-terminal-budget control gave 174 certified 10-digit inputs at C, compared with 252 at D (78 additional inputs under that control). D stopped at the representation budget for 485 of the 12-digit inputs. E reduced recorded aggregate Python map-object sizes from approximately 51.96 to 2.22 MB and 118.41 to 17.19 MB; these are not peak process memory.

F retained E's observation axes. Query-work stops fell from 124 to 23 (10 digits) and from 241 to 36 (12 digits). The jump-only control added 15 and 17 certificates to E, respectively; the integrated jump plus reverse projection added 76 and 18. F's reverse-projection preparation took about 23.35 seconds in aggregate for 12-digit inputs, making cost-aware selection of retained information the next experimental question. No timing superiority is claimed.

## Conditions and evidence boundaries

- D: 5,000-piece representation budget and at most three extra stages; E: at most 12 extra axes; E/F: 30,000 query-work budget and terminal exact checking of at most eight surviving candidates.
- F uses modular constraints, CRT, interval indexing, and exact terminal checks. SymPy is used for independent reference auditing, not as the AA solver; no Pollard or Brent routine is used in these A–F solver stages.
- Candidate reduction and final certification are distinct. An interval reaching a fixed point does not itself certify a factor pair. Computational work-budget stops are not impossibility proofs.
- F reports 684 small-case comparisons against direct enumeration. Work counters are implementation-specific; single-run timings are not a speed benchmark. The staged evidence does not establish a break of RSA-2048 or a general performance advantage over primality or factorization algorithms.

## Reproduction archive — publication status

The locally verified archive `aa_direction_f_reproduce.zip` contains 20 files, including all eight A–F solver/stage Python scripts, two audit scripts, inherited records, per-input results, execution logs, and README_F.txt. SHA-256:

`3da5eb9f99d1adcdc35d8caeb5d4ee431a3b7354eed2ae8ae9fb37cc95848ebe`

Input SHA-256 (as recorded by the scripts):
- 10 digits: `1895d1dede95985b5a1503f01628e9c9b68535e0b34cda3376311818ec5cf8d7`
- 12 digits: `9ff8ef96590c8b681a28dae45a2d0a6514a9509069f6af0eb1499fb5a59d133b`

Archive commands (after extracting to a writable directory):

```sh
python aa_direction_f.py
python audit_jump_only.py
```

Python 3; install SymPy for the reference audit. Preserve the included predecessor result files. The archive itself is not yet uploaded at the time of this report; this page is a progress record, not a completed public reproduction package. The public archive should be uploaded alongside this report and verified against the hash above.

## Next stage / 次の本筋

Direction G: select whether and how to reuse boundary reverse projection from retained information, weighing the expected identification gain against preparation cost. Preserve A–F evidence and certificates. Maintain anticipatory EXPAND as an explicit development objective, and validate each successive transition without silently replacing AA with another solver.

方向Fを進めながら方向Gを準備する。保有情報の再利用そのものの費用対効果を Select し、識別成果と未確定の領域を引き継ぐ。外部の独立検証・開発を歓迎する。
