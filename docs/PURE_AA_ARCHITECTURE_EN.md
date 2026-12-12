# Pure AA architecture and benchmarks

[Repository overview](../README.md) · [Reference implementation](../pure-aa/) · [Round 10 baseline](https://github.com/Hironori-Sushiki-S11/IKERUSIKI-Adaptive-Address-Huge-Integers/commit/11d6f658c6b52156690edcb4785a55815b364c3a)

## 1. Core definition and scope

Pure Adaptive Address (AA) identifies a finite input through an ordered record of phase observations at different quotient scales. An **address** is the transcript of queries and replies. Two inputs collide if they produce the same transcript under the same deterministic policy. An adaptive policy chooses its next query from the public parameters and the transcript so far.

The reconstruction benchmark supplies the decoder with the decimal width $D$ of a positive integer $N$. Only the sensor reads $N$. The decoder has no sample list, pair labels or answer key. Exact reconstruction requires $\hat N=N$. Separation requires different transcripts for distinct paired inputs. Equal-input controls must remain together. Report unresolved cases and errors separately, and include initial scans in total query counts.

**Acceptance covers reconstruction, collision separation and observation cost.** Factor recovery and prime certificates are outside this specification. Rounds 07–09 document application boundaries. In particular, the 40-digit 0/20 in Round 08 measures legacy factor recovery. It places no bound on phase reconstruction.

## 2. Two-tier architecture

### Tier 1. Minimal axiom model — one string (Round 10)

A string of integer base $m\ge2$ reports phase as an exact exponent in $\mathbb Z/m\mathbb Z$. For the smallest $h$ with $m^h\ge10^D$, define

$$
q_j=\lfloor N/m^j\rfloor,\qquad a_j=q_j\bmod m,\qquad z_j=e^{2\pi i a_j/m},\quad 0\le j<h.
$$

Read $a_0$ once. Each subsequent Yo-nawa observation returns $\delta_j=(a_j-a_{j-1})\bmod m$, the exponent of $z_j\overline{z_{j-1}}$. Single-string intensity alone is constant.

**Sufficiency.** The recurrence $a_j=(a_{j-1}+\delta_j)\bmod m$ recovers every digit. Substituting $q_j=a_j+m q_{j+1}$ and $q_h=0$ gives

$$
N=\sum_{j=0}^{h-1}a_jm^j.
$$

Thus the transcript determines the input uniquely for every fixed finite width. **Minimality.** Zero strings give the same empty transcript for all inputs of one width. A modulus of one also gives a constant phase. One string suffices, with two the smallest integer base. This establishes minimal string count under the stated interface. It implies no optimality in runtime or number of reads.

**Safe skips.** Given decoded prefix $P=N\bmod m^j$, the possible values of $q_j$ form the integer interval

$$
\left[\left\lceil\frac{10^{D-1}-P}{m^j}\right\rceil,\left\lfloor\frac{10^D-1-P}{m^j}\right\rfloor\right].
$$

Skip a transition only when this interval is a singleton. The omitted digit is then a deterministic function of the public width and earlier replies. Without the width constraint, each next digit remains possible.

### Tier 2. High-efficiency resonance engine — five strings (Rounds 01–06 and 10)

Let $M=\{2,3,5,7,11\}$ and $L=\mathrm{lcm}(M)=2310$. Define

$$
C(r)=\sum_{m\in M}e^{2\pi i r/m},\qquad A(r)=|C(r)|^2.
$$

Conjugacy gives $A(r)=A(-r)$. Enumeration over one period verifies that each intensity class is exactly $\{r,-r\}\bmod L$. The ordered pair $(A(r),A(r+1))$ distinguishes all 2,310 residues. The [engine](../pure-aa/engine.py) represents intensities using three finite-field evaluations. Distinct evaluations certify distinct values, and conjugacy proves the remaining equalities.

**IKERU TABLE.** Scan $A(\lfloor N/L^j\rfloor)$ once per level. For adjacent candidate digits $x,y$ in base $L$, a single additional read at scale $mL^j$ gives

$$
\left\lfloor\frac{N}{mL^j}\right\rfloor\bmod m
=\left(\lfloor x/m\rfloor+(L/m)y\right)\bmod m.
$$

Higher digits vanish because $m^2$ divides $L^2$. Prefer a query that gives four distinct replies for four possible pairs. Otherwise select a string that distinguishes one unresolved digit. Such a string exists since agreement modulo every member of $M$ implies agreement modulo $L$. Each query resolves at least one digit. Round 06 also tests joint consistency across multipliers $1,2,3,5$ for the levels of $x^2-kN$.

**Order matters.** A circular shift multiplies each Fourier coefficient by a unit phase. Keeping only squared magnitudes discards that shift information. The complex FFT retains phase. In Round 02 the ordered quotient series separated all 20 controls shifted by $L$ while power alone separated none.

### Round 10 comparison

Each width has 20 originals and 20 mirrors. Round 03 supplies the 40-digit inputs and the deterministic 70-digit generator, extended to 100 digits. Each mirror negates one interior base-2310 digit modulo 2310. This preserves the entire initial five-string intensity scan and the first phase of each single string. **Each model reconstructed 120/120 inputs and separated 60/60 pairs with zero errors.**

| Decimal digits | Base 2 calls | Base 3 calls | Five-string calls | Calls saved vs 2 | Five-string evaluations | Evaluations saved vs 2 |
|---:|---:|---:|---:|---:|---:|---:|
| 40 | 5,312 | 3,360 | 764 | 85.62% | 2,684 | 49.47% |
| 70 | 9,292 | 5,880 | 1,336 | 85.62% | 4,696 | 49.46% |
| 100 | 13,284 | 8,394 | 1,904 | 85.67% | 6,704 | 49.53% |

A chord costs one call or five string evaluations. Each single phase, transition or follow-up costs one of each. With $H$ initial chord reads and $R$ follow-ups, costs are $H+R$ and $5H+R$. Savings equal $100(1-C_{5}/C_{2})$ percent using the same unit for both costs. Across widths, savings were **85.62%–85.67% in calls** and **49.46%–49.53% in string evaluations**. These sample ratios do not measure bit complexity or elapsed time.

## 3. Consolidated benchmark and reproducibility index

Each digest link selects the ZIP entry in the [archive manifest](../archives/SHA256SUMS). The [GitHub Actions workflow](../.github/workflows/aa-reproduction.yml) checks all listed archive hashes and replays Round 10. For Rounds 01–09, the table cites archived results. A checksum verifies file integrity only.

| Round and archive | Recorded outcome | SHA-256 | [Workflow](../.github/workflows/aa-reproduction.yml) coverage |
|---|---|---|---|
| [01 · Phase classes](../archives/AA_chord_2310.zip) | 1,156 intensities. Ordered pairs distinguish 2,310/2,310 residues. | [0572869bfa9a](../archives/SHA256SUMS#L4) | Hash |
| [02 · Ordered series](../archives/AA_series_2310.zip) | For each of two quotient series, 20/20 shifted pairs separated in order and 0/20 by power. | [e8c38e320e4e](../archives/SHA256SUMS#L5) | Hash |
| [03 · Scale shifts](../archives/AA_multilevel_03.zip) | 40–70 digits. 80/80 exact, 80/80 mirrors separated, 0/80 false splits. Follow-ups fell from 1,320 to 776 (41.21%), total calls from 2,640 to 2,096 (20.61%). | [9166db5f66e5](../archives/SHA256SUMS#L6) | Hash |
| [04 · Width comparison](../archives/AA_5strings_04.zip) | 20, 30, 40 digits. 60/60 exact. Follow-up savings of 38.33%, 39.44%, 40.83%, respectively. | [ec3f1ea68529](../archives/SHA256SUMS#L7) | Hash |
| [05 · Bounded quotients](../archives/AA_5strings_05.zip) | 960 series. Denominators 1, 2, 4, 8 share input period 18,480. Resolved 15,869 ambiguous intensity pairs across multipliers. | [ddd9ef61613e](../archives/SHA256SUMS#L8) | Hash |
| [06 · Joint resolution](../archives/AA_5strings_06.zip) | 69,097/69,120 blocks unique without follow-ups. One more read per remaining block, zero errors. Separate two-level test saved 43.86%–43.99% of follow-ups. | [5c7587393677](../archives/SHA256SUMS#L9) | Hash |
| [07 · Legacy projection](../archives/AA_07_rank_audit.zip) | 30,720 quadratic values matched. The legacy filter admitted zero rows before rank testing. | [64296546528e](../archives/SHA256SUMS#L10) | Hash |
| [08 · Legacy pipeline](../archives/AA_08_pipeline.zip) | 20/20 splits at each of 20 and 30 digits. At 40 digits the saved guard stopped all runs. The arbitrary-precision replay found 567 independent rows and zero dependencies in 5,242,880 observations. | [07e2099f65f9](../archives/SHA256SUMS#L3) | Hash |
| [09 · Selection comparison](../archives/AA_09_selection.zip) | 8,192 reads per input. Uniform vs linked relation counts were 2,159 vs 3,135 at 20 digits, 72 vs 102 at 30 and 2 vs 2 at 40. | [d1aefb157625](../archives/SHA256SUMS#L11) | Hash |
| [10 · Minimal model](../archives/AA_single_string_10.zip) | 40, 70, 100 digits. Each of three models achieved 120/120 exact reconstructions and 60/60 mirror separations. | [6570debb5b5e](../archives/SHA256SUMS#L14) | Hash + replay |

### Local replay

From the repository root, use Python 3.10+ with the standard library, unzip and sha256sum. The [root manifest](../SHA256SUMS) covers the specification and Round 10 ZIP. The ZIP contains a separate manifest for its inputs, source and expected outputs.

```sh
set -eu
sha256sum -c SHA256SUMS
sha256sum -c archives/SHA256SUMS
python pure-aa/check.py
work=$(mktemp -d)
unzip -q archives/AA_single_string_10.zip -d "$work"
cd "$work"
sha256sum -c SHA256SUMS
rm samples.csv runs.csv summary.csv audit.log
python reproduce.py
sha256sum -c SHA256SUMS
```

The standalone check covers the main Round 03 and 06 tests. Round 10 regenerates the pairs, per-input counts, aggregate counts and audit log. Its small-width control also checks every integer from 1 through 9,999 for both single strings.
