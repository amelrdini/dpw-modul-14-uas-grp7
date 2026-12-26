# LOG OBSERVASI EKSPERIMEN UAS CAMPUSFLOW — SCN-E1-ACC

> Satu log untuk skenario **E1 — Accuracy (15% fault)**, memuat 5 repetisi Validation-Boundary (`run_01`–`run_05`) dan 1 run Full-Stack (`R01`) yang dicatat terpisah. Seluruh angka berasal dari `experiments/results/GRP-07/` dan `07-QUALITY-SCORE/GRP-07/` hasil `uas-merge.ps1`.

---

## 1. Identitas Run
- **Group ID:** `GRP-07`
- **Dataset ID:** `DS-GRP-07` (tanggal transaksi `2026-11-28`, seed generasi `202607`)
- **Scenario ID:** `SCN-E1-ACC`
- **Run Number:** 1–5 (Validation-Boundary) + R01 (Full-Stack)
- **Waktu Eksekusi (UTC):** lihat kolom *Waktu mulai* pada tabel bagian 3 (Validation: 2026-12-11T23:47:58Z s.d. 2026-12-13T15:11:50Z).

---

## 2. Kondisi Awal (Pre-Run State)
- **Status Service / Environment:** Mode Validation-Boundary tidak memerlukan Docker. Preflight per anggota: `M1..M4/02-preflight-*` dan `01-ENVIRONMENT/preflight_GRP-07.json`. `group_execution_summary.json`: `completed_runs=25/25`, `failed_runs_count=0`, `dataset_immutability_verified=true`.
- **Checksum Dataset Dasar (`SHA-256`):** canonical `0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4`; raw file `ec0550495517229b2146609fe795fdd160a8a617a5e1bc56886d09ad2c0bc5c4` (identik pada keempat anggota, termasuk `06-SHA256-Dataset-B.txt`).
- **Mode Eksekusi:** `validation` (5 repetisi) dan `fullstack` (1 run, terpisah)

---

## 3. Hasil yang Diamati (Observed Results)
| Run | Waktu mulai (UTC) | Operator | Mesin | Seed injeksi | Masuk | Valid | Quarantine | Rate (%) | Branch | Pipeline | TP | FP | TN | FN | Precision | Recall | F1 | TNR | FPR | Durasi (s) |
| ---: | :--- | :---: | :--- | ---: | ---: | ---: | ---: | ---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 2026-12-11T23:47:58Z | M1 | `HOST-fbace7b7fd` | 2788148904 | 500 | 457 | 43 | 8.6 | VALID | SUCCESS | 43 | 0 | 425 | 32 | 1.0 | 0.5733 | 0.7288 | 1.0 | 0.0 | 0.01617 |
| 2 | 2026-12-11T23:47:58Z | M1 | `HOST-fbace7b7fd` | 1072608362 | 500 | 459 | 41 | 8.2 | VALID | SUCCESS | 41 | 0 | 425 | 34 | 1.0 | 0.5467 | 0.7069 | 1.0 | 0.0 | 0.026257 |
| 3 | 2026-12-13T15:11:46Z | M2 | `HOST-77382f260c` | 962679100 | 500 | 463 | 37 | 7.4 | VALID | SUCCESS | 37 | 0 | 425 | 38 | 1.0 | 0.4933 | 0.6607 | 1.0 | 0.0 | 0.005694 |
| 4 | 2026-12-13T15:11:48Z | M2 | `HOST-77382f260c` | 3086604351 | 500 | 454 | 46 | 9.2 | VALID | SUCCESS | 46 | 0 | 425 | 29 | 1.0 | 0.6133 | 0.7603 | 1.0 | 0.0 | 0.006469 |
| 5 | 2026-12-13T15:11:50Z | M2 | `HOST-77382f260c` | 2768522388 | 500 | 454 | 46 | 9.2 | VALID | SUCCESS | 46 | 0 | 425 | 29 | 1.0 | 0.6133 | 0.7603 | 1.0 | 0.0 | 0.010461 |

**Ringkasan 5 repetisi (mean):** `quarantine_rate_percent` = 8.52 (std 0.756307, min 7.4, max 9.2); `precision` = 1.0 (std 0.0, min 1.0, max 1.0); `recall` = 0.56798 (std 0.050413, min 0.4933, max 0.6133); `f1_score` = 0.7234 (std 0.041701, min 0.6607, max 0.7603); `confusion_matrix_accuracy` = 0.9352 (std 0.007563, min 0.924, max 0.942); `specificity_tnr` = 1.0 (std 0.0, min 1.0, max 1.0); `false_positive_rate` = 0.0 (std 0.0, min 0.0, max 0.0); `post_quarantine_purity` = 0.929215 (std 0.007653, min 0.917927, max 0.936123); `completeness_rate` = 1.0 (std 0.0, min 1.0, max 1.0).

Setiap run menginjeksikan 75 fault (15% dari 500). Deteksi per jenis fault, dijumlahkan dari 5 run:

| Jenis fault | Diinjeksikan | Terkarantina | Tingkat deteksi |
| :--- | ---: | ---: | ---: |
| `E1_ARITHMETIC_TOTAL_MISMATCH` | 80 | 80 | 100.0% |
| `E1_INVALID_ENUM` | 69 | 69 | 100.0% |
| `E1_OUT_OF_RANGE_QTY` | 64 | 64 | 100.0% |
| `E1_SEMANTIC_PRICE_MISMATCH` | 80 | 0 | 0.0% |
| `E1_SEMANTIC_UNKNOWN_ITEM` | 82 | 0 | 0.0% |
| **Total** | **375** | **213** | **56.8%** |

### Full-Stack E1
- **Run Full-Stack (R01, terpisah dari statistik Validation):** DAG `fs_GRP-07_SCN-E1-ACC_r01_20261213T041127`, state `success`, durasi 470.159 detik.
- **Operator / mesin:** `M1` / `HOST-fbace7b7fd`
- **Hasil:** valid 457, invalid 43, `gold.fct_canteen_transactions` pada `warehouse_exp_db` = 434, dbt test PASS = 57, `warehouse_db` produksi tetap 238 baris.

---

## 4. Anomali atau Error yang Ditemukan
1. False negative: 162 dari 375 fault E1 (5 run) lolos, seluruhnya berjenis `E1_SEMANTIC_UNKNOWN_ITEM` (82) dan `E1_SEMANTIC_PRICE_MISMATCH` (80). Recall berkisar 0.4933–0.6133.
2. Tidak ada false positive pada semua run (Precision = 1.0). Quarantine rate 7.4%–9.2%, seluruhnya di bawah gerbang 10% sehingga branch `VALID` pada 5 dari 5 run.

---

## 5. Diagnosis Kelompok
- Fault yang menyalahi aturan di dalam satu baris tertangkap 100% pada data ini: `E1_ARITHMETIC_TOTAL_MISMATCH` (contoh alasan karantina: *total_amount (20500.0) does not match quantity (1) * unit_price (8000.0) = 8000.0*), `E1_OUT_OF_RANGE_QTY`, dan `E1_INVALID_ENUM`.
- Fault semantik (item tidak dikenal, harga tidak sesuai katalog) tidak tertangkap sama sekali (0%). Interpretasi kelompok: aturan validator hanya memeriksa isi satu baris dan tidak membandingkan nilai dengan katalog menu/harga referensi. Interpretasi ini konsisten dengan data (0 dari 162) tetapi belum diuji dengan memodifikasi validator, karena kode internal tidak boleh diubah.
- Karena sebagian fault lolos, `post_quarantine_purity` hanya 0.929215 (mean), sedikit di bawah `valid_output_ratio`.
---

## 6. Bukti Pendukung (Evidence Paths)
- **Preflight / Manifest:** `01-ENVIRONMENT/preflight_GRP-07.json`; `03-ACCURACY/GRP-07/SCN-E1-ACC/run_0N/run_manifest.json` dan `ground_truth_manifest.json`; `experiments/results/GRP-07/multi_env_consolidation_manifest.json`
- **Valid / Quarantine Output:** `03-ACCURACY/GRP-07/SCN-E1-ACC/run_0N/valid_output.json`, `quarantine_output.json`
- **Result JSON / Summary CSV:** `experiments/results/GRP-07/experiment_results.json`, `experiment_summary.csv`; `07-QUALITY-SCORE/GRP-07/scenario_statistics.csv`
- **Full-Stack (terpisah):** `experiments/results_fullstack/GRP-07/SCN-E1-ACC/run_01/` dan `fullstack_run_summary.csv`
- **Log / Screenshot:** `execution_log.txt` pada tiap folder run; screenshot anggota `member_M1..M4/02..05-*`
