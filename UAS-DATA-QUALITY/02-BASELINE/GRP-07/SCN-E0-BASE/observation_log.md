# LOG OBSERVASI EKSPERIMEN UAS CAMPUSFLOW — SCN-E0-BASE

> Satu log untuk skenario **E0 — Baseline (0% fault)**, memuat 5 repetisi Validation-Boundary (`run_01`–`run_05`) dan 1 run Full-Stack (`R01`) yang dicatat terpisah. Seluruh angka berasal dari `experiments/results/GRP-07/` dan `07-QUALITY-SCORE/GRP-07/` hasil `uas-merge.ps1`.

---

## 1. Identitas Run
- **Group ID:** `GRP-07`
- **Dataset ID:** `DS-GRP-07` (tanggal transaksi `2026-11-28`, seed generasi `202607`)
- **Scenario ID:** `SCN-E0-BASE`
- **Run Number:** 1–5 (Validation-Boundary) + R01 (Full-Stack)
- **Waktu Eksekusi (UTC):** lihat kolom *Waktu mulai* pada tabel bagian 3 (Validation: 2026-12-11T23:47:57Z s.d. 2026-12-11T23:47:58Z).

---

## 2. Kondisi Awal (Pre-Run State)
- **Status Service / Environment:** Mode Validation-Boundary tidak memerlukan Docker. Preflight per anggota: `M1..M4/02-preflight-*` dan `01-ENVIRONMENT/preflight_GRP-07.json`. `group_execution_summary.json`: `completed_runs=25/25`, `failed_runs_count=0`, `dataset_immutability_verified=true`.
- **Checksum Dataset Dasar (`SHA-256`):** canonical `0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4`; raw file `ec0550495517229b2146609fe795fdd160a8a617a5e1bc56886d09ad2c0bc5c4` (identik pada keempat anggota, termasuk `06-SHA256-Dataset-B.txt`).
- **Mode Eksekusi:** `validation` (5 repetisi) dan `fullstack` (1 run, terpisah)

---

## 3. Hasil yang Diamati (Observed Results)
| Run | Waktu mulai (UTC) | Operator | Mesin | Seed injeksi | Masuk | Valid | Quarantine | Rate (%) | Branch | Pipeline | TP | FP | TN | FN | Precision | Recall | F1 | TNR | FPR | Durasi (s) |
| ---: | :--- | :---: | :--- | ---: | ---: | ---: | ---: | ---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 2026-12-11T23:47:57Z | M1 | `HOST-fbace7b7fd` | 808417662 | 500 | 500 | 0 | 0.0 | VALID | SUCCESS | 0 | 0 | 500 | 0 | N/A | N/A | N/A | 1.0 | 0.0 | 0.027386 |
| 2 | 2026-12-11T23:47:57Z | M1 | `HOST-fbace7b7fd` | 2600595353 | 500 | 500 | 0 | 0.0 | VALID | SUCCESS | 0 | 0 | 500 | 0 | N/A | N/A | N/A | 1.0 | 0.0 | 0.021804 |
| 3 | 2026-12-11T23:47:58Z | M1 | `HOST-fbace7b7fd` | 2511630414 | 500 | 500 | 0 | 0.0 | VALID | SUCCESS | 0 | 0 | 500 | 0 | N/A | N/A | N/A | 1.0 | 0.0 | 0.013955 |
| 4 | 2026-12-11T23:47:58Z | M1 | `HOST-fbace7b7fd` | 3167055810 | 500 | 500 | 0 | 0.0 | VALID | SUCCESS | 0 | 0 | 500 | 0 | N/A | N/A | N/A | 1.0 | 0.0 | 0.013657 |
| 5 | 2026-12-11T23:47:58Z | M1 | `HOST-fbace7b7fd` | 3507573480 | 500 | 500 | 0 | 0.0 | VALID | SUCCESS | 0 | 0 | 500 | 0 | N/A | N/A | N/A | 1.0 | 0.0 | 0.013492 |

**Ringkasan 5 repetisi (mean):** `quarantine_rate_percent` = 0.0 (std 0.0, min 0.0, max 0.0); `confusion_matrix_accuracy` = 1.0 (std 0.0, min 1.0, max 1.0); `specificity_tnr` = 1.0 (std 0.0, min 1.0, max 1.0); `false_positive_rate` = 0.0 (std 0.0, min 0.0, max 0.0); `completeness_rate` = 1.0 (std 0.0, min 1.0, max 1.0); `post_quarantine_purity` = 1.0 (std 0.0, min 1.0, max 1.0); `sla_breach_count` = 0.0 (std 0.0, min 0.0, max 0.0); `processing_duration_seconds` = 0.018059 (std 0.006287, min 0.013492, max 0.027386).

- **Precision / Recall / F1 / detection rate:** N/A pada semua run, karena tidak ada fault yang diinjeksikan (TP+FN = 0 dan TP+FP = 0).
- **Arrival lag (run_01):** `measured_records=500`, `on_time=500`; lag positif min 8.0 s, maks 46773.0 s, mean 23641.148 s, di bawah batas SLA `86400` s.

### Full-Stack E0
- **Run Full-Stack (R01, terpisah dari statistik Validation):** DAG `fs_GRP-07_SCN-E0-BASE_r01_20261213T040209`, state `success`, durasi 548.141 detik.
- **Operator / mesin:** `M1` / `HOST-fbace7b7fd`
- **Hasil:** valid 500, invalid 0, `gold.fct_canteen_transactions` pada `warehouse_exp_db` = 473, dbt test PASS = 57, `warehouse_db` produksi tetap 238 baris.

---

## 4. Anomali atau Error yang Ditemukan
1. Tidak ada record yang dikarantina dan tidak ada false positive pada 5 repetisi (FP = 0, TNR = 1.0).
2. Pada Full-Stack E0, 500 record valid masuk, namun `gold.fct_canteen_transactions` di `warehouse_exp_db` berisi 473 baris (selisih 27). Penyebab selisih ini belum diselidiki kelompok.

---

## 5. Diagnosis Kelompok
- Dataset B (500 record) lolos penuh melalui kontrak validator baris-tunggal, sehingga baseline dapat dipakai sebagai pembanding E1–E4. Nilai P/R/F1 yang N/A bukan kegagalan, melainkan konsekuensi tidak adanya fault.
---

## 6. Bukti Pendukung (Evidence Paths)
- **Preflight / Manifest:** `01-ENVIRONMENT/preflight_GRP-07.json`; `02-BASELINE/GRP-07/SCN-E0-BASE/run_0N/run_manifest.json` dan `ground_truth_manifest.json`; `experiments/results/GRP-07/multi_env_consolidation_manifest.json`
- **Valid / Quarantine Output:** `02-BASELINE/GRP-07/SCN-E0-BASE/run_0N/valid_output.json`, `quarantine_output.json`
- **Result JSON / Summary CSV:** `experiments/results/GRP-07/experiment_results.json`, `experiment_summary.csv`; `07-QUALITY-SCORE/GRP-07/scenario_statistics.csv`
- **Full-Stack (terpisah):** `experiments/results_fullstack/GRP-07/SCN-E0-BASE/run_01/` dan `fullstack_run_summary.csv`
- **Log / Screenshot:** `execution_log.txt` pada tiap folder run; screenshot anggota `member_M1..M4/02..05-*`
