# LOG OBSERVASI EKSPERIMEN UAS CAMPUSFLOW — SCN-E2-COMP

> Satu log untuk skenario **E2 — Completeness (15% fault)**, memuat 5 repetisi Validation-Boundary (`run_01`–`run_05`) dan 1 run Full-Stack (`R01`) yang dicatat terpisah. Seluruh angka berasal dari `experiments/results/GRP-07/` dan `07-QUALITY-SCORE/GRP-07/` hasil `uas-merge.ps1`.

---

## 1. Identitas Run
- **Group ID:** `GRP-07`
- **Dataset ID:** `DS-GRP-07` (tanggal transaksi `2026-11-28`, seed generasi `202607`)
- **Scenario ID:** `SCN-E2-COMP`
- **Run Number:** 1–5 (Validation-Boundary) + R01 (Full-Stack)
- **Waktu Eksekusi (UTC):** lihat kolom *Waktu mulai* pada tabel bagian 3 (Validation: 2026-12-13T15:11:51Z s.d. 2026-12-14T14:55:06Z).

---

## 2. Kondisi Awal (Pre-Run State)
- **Status Service / Environment:** Mode Validation-Boundary tidak memerlukan Docker. Preflight per anggota: `M1..M4/02-preflight-*` dan `01-ENVIRONMENT/preflight_GRP-07.json`. `group_execution_summary.json`: `completed_runs=25/25`, `failed_runs_count=0`, `dataset_immutability_verified=true`.
- **Checksum Dataset Dasar (`SHA-256`):** canonical `0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4`; raw file `ec0550495517229b2146609fe795fdd160a8a617a5e1bc56886d09ad2c0bc5c4` (identik pada keempat anggota, termasuk `06-SHA256-Dataset-B.txt`).
- **Mode Eksekusi:** `validation` (5 repetisi) dan `fullstack` (1 run, terpisah)

---

## 3. Hasil yang Diamati (Observed Results)
| Run | Waktu mulai (UTC) | Operator | Mesin | Seed injeksi | Masuk | Valid | Quarantine | Rate (%) | Branch | Pipeline | TP | FP | TN | FN | Precision | Recall | F1 | TNR | FPR | Durasi (s) |
| ---: | :--- | :---: | :--- | ---: | ---: | ---: | ---: | ---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 2026-12-13T15:11:51Z | M2 | `HOST-77382f260c` | 3836574019 | 480 | 425 | 55 | 11.4583 | INVALID | REJECTED | 55 | 0 | 425 | 0 | 1.0 | 1.0 | 1.0 | 1.0 | 0.0 | 0.006428 |
| 2 | 2026-12-13T15:11:53Z | M2 | `HOST-77382f260c` | 1316784256 | 478 | 425 | 53 | 11.0879 | INVALID | REJECTED | 53 | 0 | 425 | 0 | 1.0 | 1.0 | 1.0 | 1.0 | 0.0 | 0.006741 |
| 3 | 2026-12-13T15:11:54Z | M2 | `HOST-77382f260c` | 3042862280 | 474 | 425 | 49 | 10.3376 | INVALID | REJECTED | 49 | 0 | 425 | 0 | 1.0 | 1.0 | 1.0 | 1.0 | 0.0 | 0.00863 |
| 4 | 2026-12-14T14:55:06Z | M3 | `HOST-cf7d41eb10` | 2166013798 | 470 | 425 | 45 | 9.5745 | VALID | SUCCESS | 45 | 0 | 425 | 0 | 1.0 | 1.0 | 1.0 | 1.0 | 0.0 | 0.007807 |
| 5 | 2026-12-14T14:55:06Z | M3 | `HOST-cf7d41eb10` | 907971174 | 475 | 425 | 50 | 10.5263 | INVALID | REJECTED | 50 | 0 | 425 | 0 | 1.0 | 1.0 | 1.0 | 1.0 | 0.0 | 0.008852 |

**Ringkasan 5 repetisi (mean):** `quarantine_rate_percent` = 10.59692 (std 0.724675, min 9.5745, max 11.4583); `precision` = 1.0 (std 0.0, min 1.0, max 1.0); `recall` = 1.0 (std 0.0, min 1.0, max 1.0); `f1_score` = 1.0 (std 0.0, min 1.0, max 1.0); `completeness_rate` = 0.9508 (std 0.007694, min 0.94, max 0.96); `content_completeness_ratio` = 0.894031 (std 0.007247, min 0.885417, max 0.904255); `eq7_completeness_ratio` = 0.85 (std 0.0, min 0.85, max 0.85); `omission_count` = 24.6 (std 3.847077, min 20.0, max 30.0); `post_quarantine_purity` = 1.0 (std 0.0, min 1.0, max 1.0).

- **Completeness / omisi:** `omission_count` per run = 20, 22, 26, 30, 25 (total 123). `input_records` pada tabel lebih kecil dari 500 karena record yang dihilangkan tidak sampai ke validator.
- **Fault diinjeksikan (jumlah 5 run):** `E2_MISSING_FIELD` 114, `E2_MISSING_VALUE` 138, `E2_RECORD_OMISSION` 123.
- **Gerbang karantina 10%:** run 1, 2, 3, 5 melebihi 10% sehingga branch `INVALID` / pipeline `REJECTED`; run 4 (9.5745%) lolos `VALID` / `SUCCESS`.

### Full-Stack E2
- **Run Full-Stack (R01, terpisah dari statistik Validation):** DAG `fs_GRP-07_SCN-E2-COMP_r01_20261213T160523`, state `success`, durasi 8.889 detik.
- **Operator / mesin:** `M2` / `HOST-9094879203`
- **Hasil:** valid 425, invalid 55, `gold.fct_canteen_transactions` pada `warehouse_exp_db` = 0, dbt test PASS = tidak dijalankan (branch REJECTED), `warehouse_db` produksi tetap 238 baris.

---

## 4. Anomali atau Error yang Ditemukan
1. Keputusan branch tidak stabil antar-repetisi: 4 run ditolak dan 1 run diteruskan, hanya karena variasi jumlah fault (quarantine rate 9.5745%–11.4583%, std 0.724675) di sekitar ambang 10%.
2. `E2_RECORD_OMISSION` (123 record dijumlahkan dari 5 run) tidak bisa dikarantina karena record tidak ada. Jumlah karantina (252) sama dengan `E2_MISSING_FIELD` + `E2_MISSING_VALUE` (252).
3. Pada Full-Stack E2, branch `REJECTED` sehingga tahap hilir tidak jalan (gold = 0, dbt tidak dijalankan), dan durasi DAG hanya 8.889 detik.

---

## 5. Diagnosis Kelompok
- Fault `missing field` dan `missing value` tertangkap penuh (Recall = 1.0, Precision = 1.0) karena melanggar kontrak baris. Ketidaklengkapan akibat omisi baru terlihat lewat selisih jumlah record (completeness 0.9508, eq7 0.85), bukan lewat karantina.
- Nilai karantina mendekati ambang 10% membuat hasil branch bergantung pada seed injeksi; ini menjelaskan 4 tolak dan 1 lolos.
---

## 6. Bukti Pendukung (Evidence Paths)
- **Preflight / Manifest:** `01-ENVIRONMENT/preflight_GRP-07.json`; `04-COMPLETENESS/GRP-07/SCN-E2-COMP/run_0N/run_manifest.json` dan `ground_truth_manifest.json`; `experiments/results/GRP-07/multi_env_consolidation_manifest.json`
- **Valid / Quarantine Output:** `04-COMPLETENESS/GRP-07/SCN-E2-COMP/run_0N/valid_output.json`, `quarantine_output.json`
- **Result JSON / Summary CSV:** `experiments/results/GRP-07/experiment_results.json`, `experiment_summary.csv`; `07-QUALITY-SCORE/GRP-07/scenario_statistics.csv`
- **Full-Stack (terpisah):** `experiments/results_fullstack/GRP-07/SCN-E2-COMP/run_01/` dan `fullstack_run_summary.csv`
- **Log / Screenshot:** `execution_log.txt` pada tiap folder run; screenshot anggota `member_M1..M4/02..05-*`
