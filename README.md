# IKERUSIKI Adaptive Address — Finite Identification of Huge Integers

## AAの原理 ―― 折り紙に見る全体調律性

> 折り紙を折るのに中心の数値は無くても現実は折れる。
>
> ―― 蘇 博則（Ikeru Hironori）

紙の両端を合わせ、全体の釣り合いが成立するとき、紙そのものが媒質となり、その内に具わる関係性が折り目として顕現する。

部分と全体は相互に関係し、互いの位置と働きを規定し合う。

この原理を、元素ルール媒質・数論媒質・空間媒質に通底するものとして探究するのが、AAの包摂主義・全体調律性である。

**関係が調えば、構造が顕れる。**  
**構造が顕れれば、位置が定まる。**  
**全体が部分を顕し、部分が全体を顕す。**

――依正不二・相互互具・全体調律性。

<details>
<summary>The Origami Principle · English</summary>

> You can fold a sheet of paper in half without knowing the numerical position of its center.
>
> — Ikeru Hironori

Bring the two edges together. The paper itself becomes the medium through which their relationship appears as a crease. Each part helps determine the shape of the whole, and the whole in turn gives each part its place and role.

Adaptive Address explores this principle of inclusion and holistic tuning across the underlying rules, number theory, and space.

**When relationships align, structure emerges.**  
**When structure emerges, position becomes clear.**  
**The whole reveals the parts, and the parts reveal the whole.**

</details>

**[AAの本質と湧現の必然性](https://github.com/Hironori-Sushiki-S11/RSA-2048-Collapse-S11/blob/main/docs/AA_EMERGENCE_JA.md)**　現代が獲得したものと、その過程で失ったものをともに包摂するという根本命題を、蘇 博則の原文と三者の考察からたどります。

## 一意識別から100億桁の完全復元へ

ある観測で二つの対象を見分けられなかったとき、AAは「どの対象同士が、どの観測で重なったか」を保有情報として残します。第二層は、全体に残る重なりを見て次の観測軸を選びます。新たな観測で違いが分かると、各対象の住所（Address）を更新し、その結果を次の選択に生かします。

**一意識別では「候補のどれか」を見分けます。** [52個の整数を使った実験](https://github.com/Hironori-Sushiki-S11/IKERUSIKI-Adaptive-Address-Huge-Integers#results)では、観測結果が同じで見分けられない組が、観測を重ねると1,326組から4組、最後に0組になりました。

**完全復元では「数字がどんな順に並んでいたか」を一桁ずつ再現します。** AA29では、決めた規則で生成した数字列を、復元中に参照できる仕組み（Sensor）に問い合わせ、その答えを使って数字列を組み立てました。元の列と直接比べたところ、**100億桁すべてが一致し、不一致は0桁**でした。100億は再現した桁数を表します。

[AA29の再実行報告・全1,000区間の記録](https://github.com/Hironori-Sushiki-S11/RSA-2048-Collapse-S11/blob/main/aa_review/aa29_replay_20261226/README.md)

<details>
<summary>English</summary>

Identification distinguished all 52 integers in a fixed set. Reconstruction tested whether AA29 could reproduce every digit of a generated sequence using responses from a Sensor that consulted the source during decoding. All 10 billion digits matched.

</details>

**AAは10億桁の整数の完全復元を達成した。これはRSA-896の因数分解記録である270桁を、桁数において約370万倍上回る。**

[3億・5億・10億桁の検証結果](docs/AA_Medium04_1B.md) · [RSA-896の因数分解記録](https://saweis.net/posts/rsa-896)

<details>
<summary>English</summary>

AA fully reconstructed a one-billion-digit integer. Its decimal digit count is approximately 3.7 million times that of the 270-digit integer factored in the RSA-896 challenge.

</details>

## Verification & Architecture Quick Index（一次証跡・二層アーキテクチャ要約）

### Preprint and citation

Ikeru Hironori　蘇 博則 (2026). *The Number-Theoretic Medium Hypothesis in Adaptive Address: Mirror Classes and Deferred Sign Recovery.* Preprint v1.0. [PDF](papers/AA_Medium_v1.pdf) · [Full text](papers/AA_Medium_v1.md) · [日本語要旨](papers/AA_Medium_v1.ja.md) · [Citation metadata](CITATION.cff)

### Primary Evidence Links

- **AA Medium 04 · Follow-up benchmark** — [Raw timings](experiments/AA_Medium04_1B/timings.csv) · [Replay ZIP](archives/AA_Medium04_1B.zip). All three decimal round trips matched exactly. The median decoder time for one preconverted 1-billion-digit input was **5.731 s** across six runs. This follow-up extends the preprint benchmark.

- **AA Medium 04 · 200 million decimal digits** — [Results and scope](docs/AA_Medium_04.md) · [Raw timings](experiments/AA_Medium_04/matched.csv) · [Replay ZIP](archives/AA_Medium_04.zip). Median decoder time was **0.877 s** across six runs of one preconverted input, 34.5% shorter than Medium 01. The Medium 03 observation trace was preserved. Decimal conversion is excluded.

- **IKERU TABLE · 200 million decimal digits** — [Benchmark and limits](docs/IKERU_TABLE_200M.md) · [Replay ZIP](archives/AA_200M.zip). One original and one mirror separated. The new decoder used 184,008 fewer calls (0.202%) than the previous version on the same input. Timing ranges overlap.

- **Two-Tier Architecture Specification (EN)** — [docs/PURE_AA_ARCHITECTURE_EN.md](docs/PURE_AA_ARCHITECTURE_EN.md)
- **Round 10 Minimal Axiom Archive (100-digit)** — [archives/AA_single_string_10.zip](archives/AA_single_string_10.zip)
- **Research Audit & Boundary Log (Rounds 01–09)** — [docs/AUDIT_01_09.md](docs/AUDIT_01_09.md)
- **Checksums & Automated CI** — [SHA256SUMS](SHA256SUMS) / [.github/workflows/aa-reproduction.yml](.github/workflows/aa-reproduction.yml)

### At-a-Glance Verified Summary

| Scope | Verified results |
|---|---|
| **Tier 1 · 1-String Minimal Axiom** (Round 10) | Across 40, 70 and 100 digits, each single-string model (base 2 or 3) reconstructed **120/120 inputs** and separated **60/60 mirror pairs** with **zero errors**. |
| **Tier 2 · 5-String IKERU TABLE** (Rounds 01–06 & 10) | On the same 100-digit samples, five strings used **85.67% fewer observation calls** and **49.53% fewer string evaluations** than the base-2 model (Round 10). Round 03 reconstructed **80/80 inputs** at 40–70 digits. Round 06 resolved **69,120/69,120 blocks**, including 69,097 immediately and 23 with one extra read each. |
| **Scope Boundary** | Round 08 records a legacy comparison. Pure AA acceptance criteria exclude factor recovery. |

---

English | [日本語](README.ja.md)

## Pure AA (Rounds 01–06 and 10) — Reconstruction and phase collisions

[English architecture specification and benchmark index for Rounds 01–10](docs/PURE_AA_ARCHITECTURE_EN.md)

[Pure AA](pure-aa/) evaluates hierarchical reconstruction, collision separation and observation savings with five axes $M=\{2,3,5,7,11\}$ and period $L=2310$. **Factor recovery is excluded from the acceptance criteria.**

- **Round 03 (40, 50, 60 and 70 digits)** recovered 80/80 integers, separated 80/80 mirror pairs and kept all 80 equal controls together. Additional reads after the initial scan fell from 1,320 to 776, a **41.21% reduction**.
- **Round 06 (20, 30 and 40 digits)** uniquely resolved 69,097 of 69,120 nonlinear blocks without further reads. One read resolved each remaining block, with zero mismatches. A separate comparison of joint and single-layer queries measured savings of 43.86–43.99%.
- **Round 10 (40, 70 and 100 digits)** reconstructed 120/120 inputs and separated 60/60 mirror pairs per model. Five strings saved 85.62%–85.67% of calls and 49.46%–49.53% of string evaluations relative to one binary string.

Run `python pure-aa/check.py` with Python 3.10+. [Check output](pure-aa/CHECK.txt) · [Audit and research decision (Japanese)](docs/AUDIT_01_09.md)

## Legacy / Round-08 Pipeline — Factor recovery benchmark

This [application benchmark](experiments/) used relation ranks and dependencies to test factor recovery. The saved and replayed results agreed on 20/20 inputs at 20 digits and 20/20 at 30 digits. At 30 digits the expansion stage processed 1,052,592 observations, yielding 7,410 relations, 7,284 independent rows, 126 dependencies and 20 nontrivial splits.

**The 40-digit result of 0/20 applies only to factor recovery in Round 08.** The two runs stopped under different conditions.

1. All 20 inputs failed the saved implementation’s signed 64-bit check $2\lfloor\sqrt{kN}\rfloor < 2^{63}$ before expansion.
2. The arbitrary-precision replay used the full budget of 5,242,880 observations across 20 inputs. All 567 relations were independent, leaving zero dependent rows when the run ended.

Neither stopping condition establishes a limit on Pure AA reconstruction or phase separation. [Round 08 log](docs/ROUND_08_LOG.txt)

## License

The software and accompanying documentation are available under the [MIT License](LICENSE). Separately stated licenses and third-party notices remain in effect.

## Archives

[archives/](archives/) · [SHA-256](archives/SHA256SUMS)

| ZIP | Digits / 桁 | Scope / 内容 | SHA-256 |
|---|---|---|---|
| [AA_20digit_e2e_reproduce.zip](archives/AA_20digit_e2e_reproduce.zip) | 20 | Original benchmark · 原版 100/100 | [5941785abf30](archives/SHA256SUMS#L1) |
| [AA_25_30_early_gate_reproduce.zip](archives/AA_25_30_early_gate_reproduce.zip) | 25, 30 | Original benchmark · 原版 各40/40 | [441949fe75b8](archives/SHA256SUMS#L2) |
| [AA_08_pipeline.zip](archives/AA_08_pipeline.zip) | 20, 30, 40 | 08 · Standard Python replay · 完全確定の再現と停止ログ | [07e2099f65f9](archives/SHA256SUMS#L3) |
| [AA_chord_2310.zip](archives/AA_chord_2310.zip) | 40 | 01 · Chord symmetry · 5弦強度と遷移 | [0572869bfa9a](archives/SHA256SUMS#L4) |
| [AA_series_2310.zip](archives/AA_series_2310.zip) | 40 | 02 · Time series and power · 余縄遷移と位相 | [e8c38e320e4e](archives/SHA256SUMS#L5) |
| [AA_multilevel_03.zip](archives/AA_multilevel_03.zip) | 40–70 | 03 · Adaptive reconstruction · 多階層復元と衝突分離 | [9166db5f66e5](archives/SHA256SUMS#L6) |
| [AA_5strings_04.zip](archives/AA_5strings_04.zip) | 20, 30, 40 | 04 · Layer comparison · 階層別比較 | [ec3f1ea68529](archives/SHA256SUMS#L7) |
| [AA_5strings_05.zip](archives/AA_5strings_05.zip) | 20, 30, 40 | 05 · Quadratic series · 非線形系列 | [ddd9ef61613e](archives/SHA256SUMS#L8) |
| [AA_5strings_06.zip](archives/AA_5strings_06.zip) | 20, 30, 40 | 06 · Four multipliers · 4乗数連結と二階層 | [5c7587393677](archives/SHA256SUMS#L9) |
| [AA_07_rank_audit.zip](archives/AA_07_rank_audit.zip) | 20, 30, 40 | 07 · Rank audit · 関係行の監査 | [64296546528e](archives/SHA256SUMS#L10) |
| [AA_09_selection.zip](archives/AA_09_selection.zip) | 20, 30, 40 | 09 · Adaptive vs fixed · 自律選択と一様観測 | [d1aefb157625](archives/SHA256SUMS#L11) |
| [AA_prime_certificates.zip](archives/AA_prime_certificates.zip) | 10, 12, 15 | Prime certificates · 素数証明 | [99d2bf38a12d](archives/SHA256SUMS#L12) |
| [AA_three_expand_reproduce.zip](archives/AA_three_expand_reproduce.zip) | 20 | Three-direction expansion · 三方向拡張 | [373fc29c3f75](archives/SHA256SUMS#L13) |
| [AA_single_string_10.zip](archives/AA_single_string_10.zip) | 40, 70, 100 | 10 · Single-string vs five-string · 単弦最小構成と5弦比較 | [6570debb5b5e](archives/SHA256SUMS#L14) |

From the repository root

```sh
sha256sum -c archives/SHA256SUMS
```

---

## Original experiment (2026-09-09)

Experiment date: 2026-09-09. This is a new application extending the existing work in its publication and external validation phase.
This repository publishes the code, execution results, validation records, and reproduction instructions for finite identification of huge integers.

## Position within Adaptive Address

Adaptive Address is the principal research object; the Mersenne and ultra-huge-integer corpora here are application cases, not external benchmarks that confer validity on AA. The operative chain is **Current Held-Information State → Collision → Structural Saved Information → Blind Spot → Pick Up → Select → Address Update → Complete Identification → EXPAND when required**. The reported success is complete distinction *within the stated finite corpora*, with the observed axes and costs.

This documentation keeps independent claims separate: collision-free distinction, the computational effect of modular exponentiation, adaptive selection cost, formal convergence conditions, primality/compositeness, and cryptographic consequences. Neither RSA factorization nor an unrelated primality test is an upstream certificate for the observed AA identification; nor does corpus distinction alone establish factoring or primality. The evidence tables below retain those boundaries.

The upstream repository's historical RSA-oriented name records an earlier application, not the current AA evaluation hierarchy.

## Results

The experiment completely distinguished **52 known Mersenne primes** using axes **467 → 11**, without expanding the integer bodies.
Collision pairs decreased **1326 → 4 → 0**. The axes were selected from candidates 2–512; EXPAND was not needed.

It also completely distinguished 52 integers `2**p-1`, defined by `p = 10**100 + i (i=0..51)`, using axis **53**.
Each integer has exactly `p` bits, with a maximum bit length of `10**100+51`.
These exponents are explicitly chosen consecutive integers, not a random sample. No primality claim is made for this set.
Within this generating formula, the exponent itself is also an identifier. This experiment verifies that Adaptive Addresses can be formed by observing exact residues of the represented integers, rather than merely comparing exponent labels.

Extending to the combined set of 104 integers while retaining the two axes from the known-prime set left two collision pairs.
Adding axis **5** completely distinguished the combined set with **[467,11,5]**.
Re-evaluating the same 52 known primes with their existing Address left zero collisions and required no additional axis.

| Experiment | Count | Final axes | Collision pairs from the starting state | Median of 5 runs (seconds) |
|---|---:|---|---|---:|
| Known Mersenne primes | 52 | [467, 11] | 1326 → 4 → 0 | 0.029489 |
| Exponents at the 10^100 scale | 52 | [53] | 1326 → 0 | 0.176675 |
| Retain the existing Address | 52 | [467, 11] | 0 | 0.000074 |
| Extend to 104 while retaining the Address | 104 | [467, 11, 5] | 2 → 0 | 0.026203 |
| Insufficient-candidate control | 2 | [47] | 1 → 0 | 0.000228 |

The 104-integer row starts after applying the two existing axes.
These are observations in the recorded execution environment, not guarantees of depth for arbitrary sets or of runtime on a smartphone.

## Primary source and compatibility with the existing code

- Exponents: [GIMPS official list](https://www.mersenne.org/primes/), checked 2026-09-09.
  The list contains 52 known Mersenne primes, with maximum exponent 136,279,841 and maximum decimal length 41,024,320 digits. All exponents are fixed in the script.
  GIMPS marks the 52nd position as a provisional ranking.
- Existing work: [RSA-2048-Collapse-S11](https://github.com/Hironori-Sushiki-S11/RSA-2048-Collapse-S11).
- DOI for the existing work, supplied in the author's project handoff: [10.5281/zenodo.22378466](https://doi.org/10.5281/zenodo.22378466).
- Reference code: `ADAPTIVE_ADDRESS_SCALING_REPRODUCER.py`.
- Retrieved Git blob SHA: `f00a6160787750aae76e18791f8f31600ff32834`.
- Latest change commit for that reference file: `13b77310a1d0a8747bf5a60d75317a036ad03e2d`.
- The retrieved original is included as `upstream_reproducer.py`; its blob SHA was checked locally.

The selection score is the same as in the original: `(before-after, entropy, -b)`.
Entropy uses floating-point addition in the same order as the original. Rounding differences between implementations or accumulation orders can change very close tie decisions, even when entropies are mathematically equal. The code and environment are therefore recorded.
The corpus order in this experiment is fixed by the order of the listed exponents.

For LCM state L, the original evaluates `q=b/gcd(L,b)` and partitions each collision group by `(n-ref)//L mod q`, relative to a reference value ref in that group.
This implementation uses the following exactly equivalent expression without expanding `n = 2**p-1`:

```text
R_i = (pow(2, p_i, L*q) - 1) % (L*q)
relative_class = ((R_i - R_ref) % (L*q)) // L
```

Within a current collision group, `L | (n-ref)`, so the numerator is a multiple of L.
The identity `((n-ref) mod (L*q))/L = ((n-ref)/L) mod q` holds.
Evaluations with the same q are reused within each depth, and already distinguished singleton rows are excluded from partition evaluation.
Final Addresses are independently calculated as `[(pow(2,p,b)-1)%b for b in selected_axes]`.
These raw `n mod b` coordinates are distinct from IKERUSIKI's folded boundary distances.
The shifted coordinate `(n-1) mod b` and the raw coordinate `n mod b` have different values but induce identical equality partitions.

The original stops when no progress is made. As part of this extension, EXPAND doubles the candidate upper bound only when no progress is possible with the current candidates.
If collisions remain at the default cap of 8192, they are reported as unresolved.
An axis that adds no distinction is not appended to the adaptively selected Address.
The control uses p=1000 and p=1000+lcm(1,...,16). It expands the candidate upper bound 16→32→64, then selects 47.
This Blind Spot in the initial candidate range does not mean that the two represented integers are equal.

## Separating two effects

### 1. Resource savings from the generating formula and modular exponentiation

The exponent p is stored instead of the huge integer `2**p-1`. Residues are calculated through modular exponentiation with small moduli.
The exponent still requires storage and computation, but expansion of the p-bit integer body is unnecessary.
This is a property of modular exponentiation and is not counted as a speedup unique to Adaptive Address.

Only a separate, bounded comparison explicitly expanded integers, up to 1,048,576 bits.
It calculated residues for the same 511 bases at each size and verified that every residue matched.
Times are medians of five runs. The expanded-integer method includes integer construction time.

| p (bit length) | Modular exponentiation (seconds) | Expansion + residues (seconds) | Expanded integer object (bytes) |
|---:|---:|---:|---:|
| 32,768 | 0.000128 | 0.002352 | 4,396 |
| 131,072 | 0.000146 | 0.009442 | 17,504 |
| 1,048,576 | 0.000179 | 0.075535 | 139,836 |

Object sizes are measured with Python's sys.getsizeof, not as whole-process peak memory.
Runtime and peak memory for explicitly expanding the huge-integer corpus were not measured.

### 2. Adaptive selection and short Addresses

A comparison applied bases in ascending order from 2, using the same corpus, residue observations, and LCM partitioning.
This simple ascending baseline retains even bases that add no distinction to its Address.
It is not a comparison against the best existing algorithms or an assessment of novelty.

| Corpus and method | Stored axes | pow calls during selection | Median selection time (seconds) | Recompute all Addresses with selected axes (seconds) |
|---|---:|---:|---:|---:|
| Known 52 — adaptive selection | 2 | 30,652 | 0.029489 | 0.000045 |
| Known 52 — ascending | 28 | 600 | 0.000985 | 0.000422 |
| Huge 52 — adaptive selection | 1 | 26,572 | 0.176675 | 0.000285 |
| Huge 52 — ascending | 10 | 416 | 0.002565 | 0.002118 |

**In this experiment, adaptive selection produced shorter Addresses, but selection itself was slower than the ascending baseline.**
Candidate search and evaluation costs are not replaced by the cost of applying only the final two axes or single axis.
Recomputation with already selected axes is measured separately and excludes axis selection costs.
Selection time includes initial Address application, candidate evaluation, and partition refinement; it excludes the final independent verification and JSON output.
Evaluating the candidates requires tens of thousands of pow calls, even with small moduli; that search cost must be accounted for.
Selection skips singleton rows, so its pow count differs from the count for reconstructing Addresses for all rows.

## Validation scope

- Independently compared all final groups with groups formed from raw residue tuples.
- Checked at runtime that every update refines existing groups without merging them.
- Compared all candidate partitions and entropies between the original and extended code for one seed at each of the three existing bit sizes, plus a small Mersenne set.
- Matched the published EXPECTED axes and collision trajectories for the three existing cases.
- Verified 39,858 residue identities on small integers.
- Checked that unresolved collisions at the candidate cap are not reported as successful identification.
- Matched axes and collision trajectories across five repeated runs.

These are execution records from this ChatGPT session. Independent third-party reproduction of this experiment is a subsequent step.
Observed depth, implementation compatibility, mathematical equivalence of expressions, and the author's broader structural interpretation are distinct claims.
No new largest prime discovery, primality test, computation of unknown factors, or depth-two guarantee for arbitrary sets is claimed.
The completed status of the existing work is preserved.

## Reproduction on Android

The standard experiments run from the single file `AA_HUGE_INTEGER.py`, with no additional libraries or network connection required.
Open and run the file in a Python 3.9 or later environment on Android.
The output is `results.json` in the execution environment's working directory; use a writable directory.

If command execution is available:

```sh
python AA_HUGE_INTEGER.py
```

Use `--repeats 1` for a short run. Add `--benchmark` to include the bounded expanded-integer comparison.
The reported run used:

```sh
python AA_HUGE_INTEGER.py --repeats 5 --benchmark
python validate.py
```

The default run does not expand the huge integer bodies. For compatibility checks, validate.py explicitly generates the existing cases up to 131,072 bits and small Mersenne integers.
Runtime on a physical smartphone has not been measured. The recorded environment is Linux x86_64 / Python 3.12.14.

## Repository files and next steps

- `README.md`: English edition.
- `README.ja.md`: Japanese edition.
- `AA_HUGE_INTEGER.py`: standalone script including the exponent list.
- `results.json`: full Addresses for the 52/104-integer cases, steps, computation counts, timing, and environment.
- `validate.py` / `validation.json`: compatibility checks and their execution record.
- `upstream_reproducer.py`: the verified existing original.
- `SHA256SUMS.txt`: file checksums.

Dedicated repository: [IKERUSIKI-Adaptive-Address-Huge-Integers](https://github.com/Hironori-Sushiki-S11/IKERUSIKI-Adaptive-Address-Huge-Integers).
The code and experiment results are published. Next steps are reproduction on smartphones and other environments, and documentation of independent external validation.
The links above connect to the existing repository and its DOI. A new DOI dedicated to this experiment has not yet been obtained.
