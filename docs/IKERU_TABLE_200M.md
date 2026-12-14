# IKERU TABLE 演算機 ｜ 200 million decimal digits

2026-12-14 · [Replay ZIP](../archives/AA_200M.zip) · [Round 10 reference](../archives/AA_single_string_10.zip) · [Architecture](PURE_AA_ARCHITECTURE_EN.md)

One deterministic 200,000,000-digit original, one mirror and a repeated-input control. All five decoders reconstructed the base-2310 digits, separated the mirror despite matching initial observations, and reproduced the original trace. Mode 3 also passed a digit-for-digit decimal round trip. This is a finite reconstruction benchmark. It does not test factor recovery.

## Same-input comparison

| Mode | Policy | Logical calls | Median seconds | Range, seconds | Peak KiB¹ |
|---|---|---:|---:|---:|---:|
| 0 | Round 10 five-string rule, C++ port | 93,979,026 | 4.177 | 4.129–4.405 | 350,080 |
| 1 | Previous version from the 100M run | 91,051,825 | 1.122 | 1.096–1.236 | 350,208 |
| 2 | Three-way responses, first eligible axis | 90,868,144 | 1.111 | 1.105–1.179 | 354,412 |
| 3 | Feedback and registration budget | 90,867,817 | 1.113 | 1.060–1.196 | 354,408 |
| 4 | Mode 3 with one registration deferred | 90,867,817 | 1.123 | 1.107–1.135 | 354,416 |

Five runs per mode in rotating order on the same preconverted input. Times cover observation and reconstruction in radix 2310. GMP conversion, decimal verification and mirror controls are separate. ¹ Peak resident memory through original decoding in a separate single-mode process. Initial five-string chords count as one call each. A lookup replaces each chord with its verified candidate class. The sensor holds all input digits. The decoder receives only the level count and sensor replies.

## 何が効いたか

前回版から減った184,008回のうち、183,681回は4候補を3通りに分ける観測を採用した時点で減った。残り327回が軸の再選択による差だった。別の10万桁100件では再選択が45勝2分53敗で、合計67回増えた。軸の再選択に一貫した優位性は見られず、前回版と今回版の実行時間の範囲も重なる。

実例として下位を0とする階層230と231で、4候補に対する軸5の予測値は順に3、0、1、3だった。観測値は0だったので、追加の単独照会なしで (1996, 693) に確定した。3が返ればもう1回照会する。実測例は ZIP 内の `examples.csv` に収録した。

登録予算は初期32、上限64。再利用で1回復し、登録で1消費する。9回目の登録機会だけを見送ると停止・再開は各107回から111回に、新規評価は2,283回から2,311回に変わった。最終出力と観測数は同じだった。登録判断と観測軸の再選択は別の処理である。

## Interpretation and replay

Three-way observations accounted for 183,681 of the 184,008 calls saved against mode 1. Adaptive axis choice saved a further 327 on this input but cost 67 extra calls across 100 other inputs of 100,000 digits each. There is no consistent advantage for the adaptive tie-break. The timing ranges overlap.

Use Linux x86-64 with g++, GMP C++ development files, Python 3.10+, unzip and sha256sum. From the repository root, unpack into a fresh directory. The full test regenerates the large input and overwrites the extracted result files. Keep a separate copy for comparison.

```bash
sha256sum -c archives/SHA256SUMS --ignore-missing
unzip -q archives/AA_200M.zip -d aa-200m
cd aa-200m
sha256sum -c SHA256SUMS
python3 report.py
bash replay.sh
```

The first Python command checks the supplied observations and summarizes them. The shell script runs the full experiment. Repository CI verifies archive integrity. Full 200M replay is manual.

- ZIP SHA-256 `0c73229110c009704c12114412f2772b2a5ccc0f8311a6e8da9662f9c9e8a05b`
- Decimal input SHA-256 `7eb563f0928a79a4adab3e8756c8e44c075e6045e2f64d7322f046e20e18e1db`
