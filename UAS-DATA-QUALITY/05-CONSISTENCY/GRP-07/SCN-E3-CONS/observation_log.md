# LOG OBSERVASI EKSPERIMEN UAS CAMPUSFLOW — SCN-E3-CONS

> Satu log untuk skenario **E3 — Consistency (15% fault)**, memuat 5 repetisi Validation-Boundary (`run_01`–`run_05`) dan 1 run Full-Stack (`R01`) yang dicatat terpisah. Seluruh angka berasal dari `experiments/results/GRP-07/` dan `07-QUALITY-SCORE/GRP-07/` hasil `uas-merge.ps1`.

---

## 1. Identitas Run
- **Group ID:** `GRP-07`
- **Dataset ID:** `DS-GRP-07` (tanggal transaksi `2026-11-28`, seed generasi `202607`)
- **Scenario ID:** `SCN-E3-CONS`
- **Run Number:** 1–5 (Validation-Boundary) + R01 (Full-Stack)
- **Waktu Eksekusi (UTC):** lihat kolom *Waktu mulai* pada tabel bagian 3 (Validation: 2026-12-13T14:47:49Z s.d. 2026-12-14T14:55:06Z).

---

## 2. Kondisi Awal (Pre-Run State)
- **Status Service / Environment:** Mode Validation-Boundary tidak memerlukan Docker. Preflight per anggota: `M1..M4/02-preflight-*` dan `01-ENVIRONMENT/preflight_GRP-07.json`. `group_execution_summary.json`: `completed_runs=25/25`, `failed_runs_count=0`, `dataset_immutability_verified=true`.
- **Checksum Dataset Dasar (`SHA-256`):** canonical `0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4`; raw file `ec0550495517229b2146609fe795fdd160a8a617a5e1bc56886d09ad2c0bc5c4` (identik pada keempat anggota, termasuk `06-SHA256-Dataset-B.txt`).
- **Mode Eksekusi:** `validation` (5 repetisi) dan `fullstack` (1 run, terpisah)

---

## 3. Hasil yang Diamati (Observed Results)
| Run | Waktu mulai (UTC) | Operator | Mesin | Seed injeksi | Masuk | Valid | Quarantine | Rate (%) | Branch | Pipeline | TP | FP | TN | FN | Precision | Recall | F1 | TNR | FPR | Durasi (s) |
| ---: | :--- | :---: | :--- | ---: | ---: | ---: | ---: | ---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 2026-12-14T14:55:06Z | M3 | `HOST-cf7d41eb10` | 2485648636 | 500 | 500 | 0 | 0.0 | VALID | SUCCESS | 0 | 0 | 425 | 75 | N/A | 0.0 | N/A | 1.0 | 0.0 | 0.005577 |
| 2 | 2026-12-14T14:55:06Z | M3 | `HOST-cf7d41eb10` | 1368782529 | 500 | 500 | 0 | 0.0 | VALID | SUCCESS | 0 | 0 | 425 | 75 | N/A | 0.0 | N/A | 1.0 | 0.0 | 0.006291 |
| 3 | 2026-12-14T14:55:06Z | M3 | `HOST-cf7d41eb10` | 1498657605 | 500 | 500 | 0 | 0.0 | VALID | SUCCESS | 0 | 0 | 425 | 75 | N/A | 0.0 | N/A | 1.0 | 0.0 | 0.005735 |
| 4 | 2026-12-14T14:55:06Z | M3 | `HOST-cf7d41eb10` | 2566672182 | 500 | 500 | 0 | 0.0 | VALID | SUCCESS | 0 | 0 | 425 | 75 | N/A | 0.0 | N/A | 1.0 | 0.0 | 0.008392 |
| 5 | 2026-12-13T14:47:49Z | M4 | `HOST-77382f260c` | 3454668543 | 500 | 500 | 0 | 0.0 | VALID | SUCCESS | 0 | 0 | 425 | 75 | N/A | 0.0 | N/A | 1.0 | 0.0 | 0.005883 |

**Ringkasan 5 repetisi (mean):** `quarantine_rate_percent` = 0.0 (std 0.0, min 0.0, max 0.0); `precision` = N/A (count=0); `recall` = 0.0 (std 0.0, min 0.0, max 0.0); `f1_score` = N/A (count=0); `confusion_matrix_accuracy` = 0.85 (std 0.0, min 0.85, max 0.85); `post_quarantine_purity` = 0.85 (std 0.0, min 0.85, max 0.85); `completeness_rate` = 1.0 (std 0.0, min 1.0, max 1.0).

- **Fault diinjeksikan (jumlah 5 run):** `E3_DUPLICATE_CONFLICT` 90, `E3_MENU_STALL_MISMATCH` 107, `E3_STALL_NAME_MISMATCH` 80, `E3_STUDENT_MAJOR_MISMATCH` 98 (total 375; 75 per run).

### Full-Stack E3
- **Run Full-Stack (R01, terpisah dari statistik Validation):** DAG `fs_GRP-07_SCN-E3-CONS_r01_20261214T222726`, state `success`, durasi 208.629 detik.
- **Operator / mesin:** `SELF` / `HOST-cf7d41eb10`
- **Hasil:** valid 500, invalid 0, `gold.fct_canteen_transactions` pada `warehouse_exp_db` = 458, dbt test PASS = 57, `warehouse_db` produksi tetap 238 baris.
- **Catatan identitas:** run ini tercatat atas nama `SELF`, bukan `M3`, karena perintah dijalankan tanpa `--member-id M3`. Run dijalankan oleh M3 di mesin `HOST-cf7d41eb10`, mesin yang sama dengan run Validation M3.

---

## 4. Anomali atau Error yang Ditemukan
1. Seluruh fault konsistensi lolos validator: TP = 0, FN = 75 pada setiap run (Recall = 0.0). Precision dan F1 bernilai N/A karena TP+FP = 0.
2. `confusion_matrix_accuracy` = 0.85 dan `post_quarantine_purity` = 0.85 pada semua run; angka tinggi pada accuracy hanya berasal dari 425 record bersih (TN), bukan dari deteksi.
3. Percobaan Full-Stack pertama M3 gagal (`Timed out ... after 420s`); menurut keterangan M3, penyebabnya DAG di Gitea lokal masih versi lama. Run yang dilaporkan di atas adalah percobaan berikutnya yang berstatus `COMPLETED`.

---

## 5. Diagnosis Kelompok
- Konflik nama stan/jurusan/menu dan duplikasi `transaction_id` hanya terlihat bila record dibandingkan dengan record lain atau data referensi. Validator pada batas ini memeriksa tiap baris secara terpisah, sehingga 75/75 fault tidak terdeteksi.
- Pada Full-Stack, 500 record valid menghasilkan 458 baris gold (selisih 42), selisih terbesar di antara run Full-Stack. Ini sejalan dengan deduplikasi `transaction_id` di hilir, tetapi baseline E0 juga selisih 27, sehingga kontribusi duplikasi saja belum dapat dipisahkan.
---

## 6. Bukti Pendukung (Evidence Paths)
- **Preflight / Manifest:** `01-ENVIRONMENT/preflight_GRP-07.json`; `05-CONSISTENCY/GRP-07/SCN-E3-CONS/run_0N/run_manifest.json` dan `ground_truth_manifest.json`; `experiments/results/GRP-07/multi_env_consolidation_manifest.json`
- **Valid / Quarantine Output:** `05-CONSISTENCY/GRP-07/SCN-E3-CONS/run_0N/valid_output.json`, `quarantine_output.json`
- **Result JSON / Summary CSV:** `experiments/results/GRP-07/experiment_results.json`, `experiment_summary.csv`; `07-QUALITY-SCORE/GRP-07/scenario_statistics.csv`
- **Full-Stack (terpisah):** `experiments/results_fullstack/GRP-07/SCN-E3-CONS/run_01/` dan `fullstack_run_summary.csv`
- **Log / Screenshot:** `execution_log.txt` pada tiap folder run; screenshot anggota `member_M1..M4/02..05-*`
