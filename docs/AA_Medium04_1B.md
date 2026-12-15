# AA Medium 04 ｜ 3億・5億・10億桁の完全復元

判定は十進原本の全桁一致。3規模とも不一致は0桁。基準の2億桁も再確認した。各桁数につき擬似乱数の整数1件を使い、復号器は変換済み入力に対して鏡像ラベルと剰余の応答を受け取った。

[再現用ZIP](../archives/AA_Medium04_1B.zip) · [全24回の計時](../experiments/AA_Medium04_1B/timings.csv) · [集計CSV](../experiments/AA_Medium04_1B/summary.csv)

**Reproduction.** Unzip the archive in a new directory and run `bash replay.sh 1000000000` on 64-bit Linux with g++, GMP and Python 3. For all four sizes run `bash replay.sh`. Each run regenerates the input from its seed. The sensor holds the converted radix-2310 digits. The decoder queries the sensor and reconstructs those digits. Timings exclude conversion and final verification. Each decimal round trip was verified separately.

ZIP SHA-256 `8e8069c9f2cf7524881cf35d116c83062516497947baf82c114a2a08ceb3f1bc`

## 1　復元結果

| 十進桁数 | 2310進桁数 | 照会数 | 遅延関係数 | 十進不一致 |
|---|---:|---:|---:|---:|
| 2億 | 59,459,891 | 90,160,910 | 1,676,710 | 0 |
| 3億 | 89,189,836 | 135,242,330 | 2,515,710 | 0 |
| 5億 | 148,649,727 | 225,402,992 | 4,193,126 | 0 |
| 10億 | 297,299,453 | 450,805,697 | 8,383,905 | 0 |

## 2　単一スレッドのデコーダ時間（秒）

| 十進桁数 | 中央値 | 最短–最長 | 1億桁当たり |
|---|---:|---:|---:|
| 2億 | 1.018 | 0.946–1.156 | 0.509 |
| 3億 | 1.588 | 1.523–1.842 | 0.529 |
| 5億 | 2.568 | 2.483–3.808 | 0.514 |
| 10億 | 5.731 | 5.204–8.397 | 0.573 |

同じ入力を6回復号し、各回で全2310進桁を照合。検算用の別試行は中央値に含めていない。表の構築、観測、復元、トレース作成を含む。実験機は Intel Xeon Platinum 8573C として認識されたLinux仮想環境。時間はマシンと負荷に依存する。

## 3　変換時間（秒）

| 十進桁数 | 十進→2310進 | 2310進→十進 |
|---|---:|---:|
| 2億 | 既存入力 | 48.31 |
| 3億 | 142.79 | 71.25 |
| 5億 | 298.95 | 109.33 |
| 10億 | 280.81 | 211.19 |

各1回。入力生成・読込と最終比較は含めない。10億桁の順変換と全規模の逆変換で並列処理を使用。準備と検算の一部は別規模の処理と重なった。上記の復号時間には加えていない。

## 4　十進原本と復元ファイルで一致した SHA-256

- 2億桁　`7eb563f0928a79a4adab3e8756c8e44c075e6045e2f64d7322f046e20e18e1db`
- 3億桁　`974bba611900fdde4f2cc29ca4db5fefbc8c931b2d7536536296065946639bc4`
- 5億桁　`1913291d94d79a353ecb1328d0d1ad61718b0572871c7b8f24899b3a96df3d34`
- 10億桁　`a9320d62fde8aed5c2559543798775684a66113f31f0572cb15b096ff306a98c`

乱数の種、全計測値、生成・復号・検算コードは再現ZIPに収録。元の研究は [Zenodo DOI 10.5281/zenodo.25221509](https://doi.org/10.5281/zenodo.25221509)。3億・5億・10億桁は今回追加した実験。
