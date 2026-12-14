# 数論媒質仮説 第4回 ｜ AA Medium 04

2026-12-15 · [再現用 ZIP / Replay package](../archives/AA_Medium_04.zip) · [計測データ / Raw timings](../experiments/AA_Medium_04/matched.csv) · [初期の2億桁実験 / Earlier 200M experiment](IKERU_TABLE_200M.md)

同じ2億桁の原本を使い、3方式を同じ実行ファイルで比較した。第4回は第3回と同じ観測記録と復元結果を保ち、処理時間の中央値を第1回比で34.5%、第3回比で50.3%短縮した。各回の番号は数論媒質仮説の実験系列を指す。

The Round 4 decoder reproduced the Round 3 observation trace and output. It ran faster than both earlier implementations in all six runs on one deterministic input. These are repeat timings on the same input. Performance on other machines and inputs may differ.

| 数論媒質 / AA Medium | 観測回数 / Calls | 中央値 / Median (s) | 最短–最長 / Range (s) |
|---|---:|---:|---:|
| 1 · 対応表共有 / Shared tables | 90,867,817 | 1.339 | 1.289–1.685 |
| 3 · 符号関係の保持 / Sign relations | 90,160,910 | 1.765 | 1.561–1.938 |
| 4 · 応答表の事前構築 / Precomputed responses | 90,160,910 | **0.877** | 0.774–0.911 |

## 何を測ったか

計時は基底2310に変換済みの配列から始め、各方式の表構築、観測、復元と記録を含む。入力ファイルの読込、GMPでの十進変換、共通ラベル表の読込、最終照合は範囲外。5弦の初回観測は同値ラベルで表し、1階層につき1回と数えた。因子回収や物理的共振は検証対象に含めていない。

第4回は軸5・7・11の122群に軸3の8群を加え、130群から408項目を起動時に構築した。小さな表への登録停止・再開は外し、観測応答に応じた軸選択は引き継いだ。複数の変更を同時に行っており、時間短縮の原因を一つに絞ることはできない。

## Timing and verification

Each implementation ran once in each of the six possible orderings, single-threaded with g++ 14.2.0 and C++17 at -O3. The timer includes decoder-specific setup, observation, reconstruction and in-memory trace recording. File I/O, GMP conversion to radix 2310, common label preparation and final equality checks are outside the timer. The sensor already holds the input digits. Each initial five-string observation uses a verified class label and counts as one call.

Round 4 builds 408 entries from 130 symmetry classes at startup. It preserves adaptive axis selection and defers ambiguous sign decisions using the same relations as Round 3. The audit checked 5,326,864 candidate-pair and axis combinations, 400 smaller decimal round trips and the full 200M radix-2310 output. It also checked repeated-input consistency, mirror separation and the Round 3 trace, including 1,676,710 sign relations.

## 再現 / Reproduction

Linux x86-64, g++, GMP C++ development files, Python 3 and unzip. Run from the repository root in a fresh extraction directory. The first block checks and summarizes the saved results.

```bash
sha256sum -c SHA256SUMS
unzip -q archives/AA_Medium_04.zip -d aa-medium-04
cd aa-medium-04
sha256sum -c SHA256SUMS
python3 report.py
```

正式比較は `matched.csv`。試作版の `bench.csv` は集計を区別した。次のコマンドは入力を再生成し、展開先の計測ファイルを更新する。

For a full replay, run the following in the extracted directory. It regenerates the large input and replaces local timing files. Use the **matched** series for the comparison above. The bench series is a prototype.

```bash
bash replay.sh
```

ZIP SHA-256 `7f3beb85ee1351f670237c7721811f3bfb625881d0f823d5cf504a9c8c086e3a`
