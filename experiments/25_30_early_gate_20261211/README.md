# 25/30-digit early certificate gate and cross-multiplier cofactor pairing
2026-12-11. Same prior 80 inputs, fresh execution, no prior answers supplied. MR/Lucas screen routes likely primes to exact recursive Pocklington/Lucas certificates. Auxiliary n±1 proof factoring uses small-prime stripping and bounded internal Brent rho only on proof auxiliary integers; old proof is fallback. Unproven likely primes remain unresolved; no universal no-loss theorem. SymPy only input generation, reference and audit.

| Digits | Mixed | Prime | Asymmetric | Balanced | Complete | Prior AA ms | New AA ms | SymPy ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|25|10/10|10/10|10/10|10/10|40/40|12127.960|4912.706|1733.373|
|30|10/10|10/10|10/10|10/10|40/40|22116.173|12905.552|6168.762|

Zero wrong outputs, zero lost prior complete results, 160 top-level certificate records, 153 stage records. Pure-prime layer 6986.488 -> 27.742 ms (25 digits), 6774.674 -> 68.921 ms (30 digits); improvements combine early routing and proof redesign, not isolated attribution. Prior times are archival, not interleaved controls. Single pass per input. SymPy also completes all 80, but does not emit the equivalent certificates.

## Matched ablation
30-digit semiprimes 20 inputs. Same multiplier order, 320 eligible axes per k, max 8 k, 32768 observations per k. Both arms retain parity pivots across k. Only equality of leftover cofactors across k is disabled in control (key (k,rem) rather than rem). Both 20/20 exact factor hits. Shared vs isolated: processed 1052592 vs 1198020; generated 1245184 vs 1343488; time 3735.323 vs 4477.960 ms; 715 cross-k pairings in shared arm. Shared uses fewer processed rows for 13 inputs, same for 7, more for 0. Actual observation count differs due to early stopping. This does not isolate all forms of cross-k information sharing. The initial run completed 80 inputs and 17 ablation pairs; remaining 3 pairs were completed in resumed process after tool time limit. No general algorithmic novelty or scaling claim.

## Archive
[AA_25_30_early_gate_reproduce.zip](../../archives/AA_25_30_early_gate_reproduce.zip), 345551 bytes, 94 entries. SHA-256 441949fe75b89672e7655f08b78838b7ece13be36eda73a810545c068b65443a.
Self-contained sources, previous hierarchy archive content and comparison data, new results, scripts, logs. Saved-output verification passed in separate extraction. Reproduce with Python 3, NumPy, SymPy 1.14.0; assertions enabled; absolute paths:
```sh
python verify_early_gate.py /absolute/path/early_gate_results.json
python early_gate_audit.py /absolute/path/fresh_results.json
python verify_early_gate.py /absolute/path/fresh_results.json
```
External CI not yet completed. The workflow reads the published ZIP from `archives/`.
