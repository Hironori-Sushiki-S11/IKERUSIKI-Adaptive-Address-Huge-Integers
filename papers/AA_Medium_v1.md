# The Number-Theoretic Medium Hypothesis in Adaptive Address: Mirror Classes and Deferred Sign Recovery

**Hironori Sushiki**  ·  Preprint v1.0  ·  15 December 2026

## Abstract

Can a decoder share predictions across distinct digit pairs and retain useful information from an ambiguous response? We study this question in Adaptive Address (AA), a finite, noiseless observation model for radix-2310 integers. Each initial label gives a digit up to reflection. For an odd axis m dividing the radix, a quotient and one divisibility flag suffice to classify the lower digit. Two reflections then partition the response parameters into (m + 1)²/2 classes. Four axes give 130 classes covering 408 table entries. When four candidate pairs produce three responses, the repeated response determines the relative sign. We prove exact recovery by propagating these relations along a path. In a matched benchmark on one preconverted 200-million-decimal-digit input, the fourth implementation preserved the third implementation’s trace and reduced median decoder time from 1.765 to 0.877 seconds. We distinguish the arithmetic guarantees from the empirical timing result.

## 1. Question and scope

The term “number-theoretic medium” denotes a working hypothesis. Arithmetic relations already present in a representation may substitute for repeated search or immediate disambiguation. We test two consequences. The first concerns reuse of a response table before a sensor reply arrives. The second concerns retention of a relative sign after a reply arrives. Neither requires a physical model of resonance.

The IKERU TABLE design motivated direct computation, reuse and feedback in the AA experiments [1]. Here the decoder receives a width and a restricted observation interface. The sensor already holds the input. We study what the decoder can reconstruct under those restrictions and the cost of this implementation. A direct copy from unrestricted storage would answer a different question.

## Relation to prior work

Recovering unknowns from relative phases has precedents in phase retrieval [2]. Propagation of binary relations along a path is elementary. Our focus is the combination of a particular modular sensor, its reflection classes and an online decision rule. We make no claim of first discovery of relative-phase recovery, an optimal sensor, a general speed advantage or a factorization method.

---

# 2. Observation model and mirror classes

Write L = 2310 and let h be the least integer with Lʰ ≥ 10ᴰ for a positive decimal width D. Write N as h radix-L digits aⱼ, least significant first, padding with zeros. A scan returns x = min(a, (−a) mod L). Labels 0 and 1155 are singletons. For any other label, sign 0 selects x and sign 1 selects L − x. The five-string implementation [1] enumerates all 2310 residues to verify that its intensity classes are these pairs. The timed decoder uses the class labels.

A single query returns a mod m for m in {2, 3, 5, 7, 11}. For adjacent digits a, b with a lower, a joint query at m in {3, 5, 7, 11} returns

> Rₘ(a,b) = ( floor(a/m) + (L/m)b ) mod m.      (1)

This is also the residue of the quotient obtained by dividing the remaining radix expansion by m and taking the floor. Higher digits vanish because m² divides L². One scan, single query or joint query costs one logical call. This convention assigns different response alphabets the same price. It does not measure bits or CPU instructions.

## Proposition 1. Reduction by two reflections

For an odd axis m dividing L, set q = floor(x/m) mod m, e = 1 if x mod m is nonzero and 0 otherwise, and v = y mod m for the upper label y. The four predicted responses depend only on (q,e,v). On this parameter space their two reflection operations have (m + 1)²/2 orbits.

**Proof.** Write x = mt + r with 0 ≤ r < m. The quotient for L − x is L/m − t − e. Thus reflecting the lower candidate replaces q by (L/m − q − e) mod m and preserves e. Reflecting the upper candidate sends v to −v mod m. Both involutions permute the four sign labels. For fixed e the first has one fixed point since 2 is invertible modulo m. The second has one fixed point as well. Each gives (m + 1)/2 orbits. The two actions are independent, so multiplication and the two choices of e give the stated count. This counts orbits, not a lower bound on table size.

| Axis m | Raw keys m³ | Reduced keys 2m² | Orbits |
| --- | --- | --- | --- |
| 3 | 27 | 18 | 8 |
| 5 | 125 | 50 | 18 |
| 7 | 343 | 98 | 32 |
| 11 | 1,331 | 242 | 72 |
| Total | 1,826 | 408 | 130 |

The earlier 122-class count used only axes 5, 7 and 11. Axis 3 cannot distinguish four pairs at once but can return three distinct values.

---

# 3. Keeping a relation when a digit is unknown

## Lemma 2. A repeated response determines parity

For two ambiguous adjacent labels, arrange the four joint responses as a two-by-two array indexed by the lower and upper signs. If the array has exactly three distinct values, its two equal entries occupy opposite corners. The repeated response therefore determines the exclusive OR of the two signs.

**Proof.** Equation (1) gives each entry as a row term plus a column term modulo m. Equality in one row forces equal column terms and hence equality in the other row. There would be at most two distinct values. The same argument excludes equality in one column. The remaining possibilities are the corners 00 and 11, or 01 and 10. Their respective parities are 0 and 1.

## An observed example

At zero-based positions 22–24 of the benchmark input, the labels were 247, 140 and 514. For the first pair at axis 3 the four responses were as follows.

| Lower sign | Upper sign | Lower digit | Upper digit | Reply |
| --- | --- | --- | --- | --- |
| 0 | 0 | 247 | 140 | 2 |
| 1 | 0 | 2063 | 140 | 1 |
| 0 | 1 | 247 | 2170 | 0 |
| 1 | 1 | 2063 | 2170 | 2 |

The observed reply 2 fixes equal signs. The next pair at axis 7 returned 5, uniquely selecting 2170 and 514. Since 2170 has sign 1, the lower digit at position 22 must be 2063. The decoder required no separate single query at that position.

## Proposition 3. Recovery on any finite path

Scan each position once. For two pending adjacent labels, use a four-way query if possible. Otherwise use a three-way query if available. Resolve any unique reply immediately. For a repeated reply, keep the parity and move the pending endpoint forward. If neither query is available, or a singleton or the end intervenes, resolve the pending endpoint by a single query. Propagate its sign backwards through stored parities.

**Proof.** A single distinguishing axis exists for every ambiguous x. Otherwise every prime divisor of L divides 2x, so square-free L divides 2x, forcing x to be a singleton. Lemma 2 ensures each unresolved edge has an exact parity. Once one endpoint is known, the other is its sign XOR that parity. Each additional query advances the leftmost pending endpoint at least one position or closes the path, and each retained edge is traversed backwards once. Hence all digits are recovered. With fixed axes, the decoder takes linear time in h and at most 2h calls, including h scans. This bound excludes radix conversion.

---

# 4. Implementation and matched experiment

The deterministic rule tries axes 5, 7 and 11 for full separation. Among eligible three-way axes it maximizes (w + 1)/(u + 2), where u counts earlier uses in this input and w counts unique replies. Ties follow 3, 5, 7, 11. No target location or earlier input history is used. Correctness does not depend on the tie-break.

**Medium 01** shares tables but disambiguates a repeated reply immediately. **Medium 03** keeps sign relations and passes the unresolved endpoint forward. **Medium 04** retains that policy. It expands 130 representatives into 408 entries at startup, stores which reply is repeated, prepares address offsets and specializes full queries by axis. This replaces the earlier incremental table-registration budget. Multiple changes were tested together, so their individual timing contributions remain unknown.

## Protocol

One pseudorandom decimal integer of width 200,000,000 gave h = 59,459,891. The seed, generator and input digests are in [3]. The sensor holds the converted digits. All three decoders ran single-threaded in the same executable compiled with g++ 14.2.0, C++17 and -O3, with assertions enabled. Each of the six possible orderings was run once, starting each decoder with fresh state.

The timer includes decoder-specific setup, queries, recovery and in-memory trace creation. It excludes file input, GMP base conversion, common label preparation, final comparison and destruction. Thus the measurements apply to the decoder only.

| Variant | Logical calls | Median (s) | Min–max (s) |
| --- | --- | --- | --- |
| Medium 01 | 90,867,817 | 1.339 | 1.289–1.685 |
| Medium 03 | 90,160,910 | 1.765 | 1.561–1.938 |
| Medium 04 | 90,160,910 | 0.877 | 0.774–0.911 |

Medium 04 took less time than either comparator in every ordering. Its median was 34.5% below Medium 01 and 50.3% below Medium 03. The decrease of 706,907 logical calls occurred between 01 and 03. Version 04 made no further reduction in calls. It reproduced the 03 trace, including 1,676,710 deferred relations.

## Checks

The audit checked 1,154² × 4 = 5,326,864 label-pair and axis combinations against direct evaluation. It also checked 100 decimal round trips at each of 20, 70, 1,000 and 100,000 digits. For the large input, the reconstructed radix array matched every source digit. A repeated input reproduced its trace. Reflecting digit 29,729,945 preserved its initial label but changed the final trace, and the reflected array was recovered exactly.

---

# 5. Interpretation and reproducibility

## What the experiment establishes

The mathematical guarantee concerns finite paths under the stated sensor. The orbit count explains why a bounded table can serve every position. The parity lemma explains what survives an ambiguous reply. Together they permit reuse without searching for earlier positions that happened to produce the same response. Actual sensor replies remain necessary.

The measurements support a narrower performance claim. On the tested input, the combined implementation reduced elapsed decoder time while preserving the earlier observation trace. Six timings of one input do not establish a distribution over inputs. The experiment supplies no independent replication, no physical evidence for resonance and no claim about the time to read or convert a decimal file. Alternative observation alphabets and query prices can change the comparison.

## Reproduction record

Use the archived package AA_Medium_04.zip at the pinned revision in [3]. On Linux x86-64, install Python 3, g++, GNU core utilities and the GMP C++ development files. Extract a fresh copy. Run sha256sum -c SHA256SUMS and python3 report.py to check the supplied files and recompute the summary. Run bash replay.sh to regenerate input, verify digests and repeat the measurements. The replay overwrites the extracted logs.

The reported series is matched.csv, generated by matched.cpp using checked.hpp. The prototype series bench.csv omits some checks and is excluded from the reported comparison. The audit source, output and smaller-input results are audit.cpp, audit.log and audit.csv.

## References

[1] H. Sushiki. IKERUSIKI Adaptive Address — Finite Identification of Huge Integers. Five-string observation model and initial class enumeration. Archive AA_single_string_10.zip, engine.py. [Source archive](https://github.com/Hironori-Sushiki-S11/IKERUSIKI-Adaptive-Address-Huge-Integers/blob/b4d8c43e7d747c76fdb5b1102a6474de5052392a/archives/AA_single_string_10.zip)

[2] B. Alexeev, A. S. Bandeira, M. Fickus and D. G. Mixon. Phase Retrieval with Polarization. SIAM Journal on Imaging Sciences 7 (2014), 35–66. [doi.org/10.1137/12089939X](https://doi.org/10.1137/12089939X)

[3] H. Sushiki. AA Medium 04. Software, matched timings and verification logs. Revision b4d8c43e7d747c76fdb5b1102a6474de5052392a. [Reproduction archive](https://github.com/Hironori-Sushiki-S11/IKERUSIKI-Adaptive-Address-Huge-Integers/blob/b4d8c43e7d747c76fdb5b1102a6474de5052392a/archives/AA_Medium_04.zip)

**Disclosure.** OpenAI ChatGPT assisted with experimental implementation, execution, analysis and manuscript preparation. This version is a preprint and has not undergone external peer review.
