# LOG OBSERVASI EKSPERIMEN UAS CAMPUSFLOW — SCN-E4-TIME

> Satu log untuk skenario **E4 — Timeliness (15% fault)**, memuat 5 repetisi Validation-Boundary (`run_01`–`run_05`) dan 1 run Full-Stack (`R01`) yang dicatat terpisah. Seluruh angka berasal dari `experiments/results/GRP-07/` dan `07-QUALITY-SCORE/GRP-07/` hasil `uas-merge.ps1`.

---

## 1. Identitas Run
- **Group ID:** `GRP-07`
- **Dataset ID:** `DS-GRP-07` (tanggal transaksi `2026-11-28`, seed generasi `202607`)
- **Scenario ID:** `SCN-E4-TIME`
- **Run Number:** 1–5 (Validation-Boundary) + R01 (Full-Stack)
- **Waktu Eksekusi (UTC):** lihat kolom *Waktu mulai* pada tabel bagian 3 (Validation: 2026-12-13T14:51:54Z s.d. 2026-12-13T14:52:01Z).

---

## 2. Kondisi Awal (Pre-Run State)
- **Status Service / Environment:** Mode Validation-Boundary tidak memerlukan Docker. Preflight per anggota: `M1..M4/02-preflight-*` dan `01-ENVIRONMENT/preflight_GRP-07.json`. `group_execution_summary.json`: `completed_runs=25/25`, `failed_runs_count=0`, `dataset_immutability_verified=true`.
- **Checksum Dataset Dasar (`SHA-256`):** canonical `0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4`; raw file `ec0550495517229b2146609fe795fdd160a8a617a5e1bc56886d09ad2c0bc5c4` (identik pada keempat anggota, termasuk `06-SHA256-Dataset-B.txt`).
- **Mode Eksekusi:** `validation` (5 repetisi) dan `fullstack` (1 run, terpisah)

---

## 3. Hasil yang Diamati (Observed Results)
| Run | Waktu mulai (UTC) | Operator | Mesin | Seed injeksi | Masuk | Valid | Quarantine | Rate (%) | Branch | Pipeline | TP | FP | TN | FN | Precision | Recall | F1 | TNR | FPR | Durasi (s) |
| ---: | :--- | :---: | :--- | ---: | ---: | ---: | ---: | ---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 2026-12-13T14:51:54Z | M4 | `HOST-77382f260c` | 2610499318 | 500 | 500 | 0 | 0.0 | VALID | SUCCESS | 0 | 0 | 425 | 75 | N/A | 0.0 | N/A | 1.0 | 0.0 | 0.0058 |
| 2 | 2026-12-13T14:51:56Z | M4 | `HOST-77382f260c` | 3680717492 | 500 | 500 | 0 | 0.0 | VALID | SUCCESS | 0 | 0 | 425 | 75 | N/A | 0.0 | N/A | 1.0 | 0.0 | 0.007284 |
| 3 | 2026-12-13T14:51:58Z | M4 | `HOST-77382f260c` | 3627089310 | 500 | 500 | 0 | 0.0 | VALID | SUCCESS | 0 | 0 | 425 | 75 | N/A | 0.0 | N/A | 1.0 | 0.0 | 0.00592 |
| 4 | 2026-12-13T14:51:59Z | M4 | `HOST-77382f260c` | 3105451533 | 500 | 500 | 0 | 0.0 | VALID | SUCCESS | 0 | 0 | 425 | 75 | N/A | 0.0 | N/A | 1.0 | 0.0 | 0.006698 |
| 5 | 2026-12-13T14:52:01Z | M4 | `HOST-77382f260c` | 975588683 | 500 | 500 | 0 | 0.0 | VALID | SUCCESS | 0 | 0 | 425 | 75 | N/A | 0.0 | N/A | 1.0 | 0.0 | 0.008868 |

**Ringkasan 5 repetisi (mean):** `quarantine_rate_percent` = 0.0 (std 0.0, min 0.0, max 0.0); `precision` = N/A (count=0); `recall` = 0.0 (std 0.0, min 0.0, max 0.0); `f1_score` = N/A (count=0); `confusion_matrix_accuracy` = 0.85 (std 0.0, min 0.85, max 0.85); `post_quarantine_purity` = 0.85 (std 0.0, min 0.85, max 0.85); `sla_breach_count` = 75.0 (std 0.0, min 75.0, max 75.0).

- **Fault diinjeksikan (jumlah 5 run):** `E4_DELAYED_ARRIVAL` 105, `E4_FUTURE_EVENT_TIMESTAMP` 139, `E4_TXN_DATE_MISMATCH` 131 (total 375; 75 per run).
- **Timeliness:** `sla_breach_count` = 75 pada setiap run (std 0). Seluruhnya lolos validator tanpa karantina.

### Full-Stack E4
- **Run Full-Stack (R01, terpisah dari statistik Validation):** DAG `fs_GRP-07_SCN-E4-TIME_r01_20261214T143909`, state `success`, durasi 186.933 detik.
- **Operator / mesin:** `M4` / `HOST-ba080d8490`
- **Hasil:** valid 500, invalid 0, `gold.fct_canteen_transactions` pada `warehouse_exp_db` = 473, dbt test PASS = 57, `warehouse_db` produksi tetap 238 baris.

---

## 4. Anomali atau Error yang Ditemukan
1. Seluruh fault timeliness (event masa depan, tanggal transaksi berbeda, keterlambatan kedatangan) lolos validator: TP = 0, FN = 75 per run.
2. Pada Full-Stack E4, 500 record valid sampai ke gold (473 baris) dan 57 dbt test PASS, walau 75 record per run melanggar SLA.

---

## 5. Diagnosis Kelompok
- Interpretasi kelompok: validator tidak membandingkan `timestamp` dengan waktu referensi batch (`2026-11-28T20:00:00Z`) atau SLA kedatangan, sehingga pelanggaran waktu tidak menjadi alasan karantina. Pelanggaran hanya terukur oleh metrik timeliness (`sla_breach_count`). Interpretasi ini konsisten dengan data (0 karantina, 75 pelanggaran per run) tetapi tidak diuji dengan mengubah validator.
- Pada Full-Stack E4, dbt test yang dijalankan (57 PASS) tidak menolak data yang melanggar SLA; kelulusan dbt test tidak otomatis menjamin dimensi timeliness terpenuhi.
---

## 6. Bukti Pendukung (Evidence Paths)
- **Preflight / Manifest:** `01-ENVIRONMENT/preflight_GRP-07.json`; `06-TIMELINESS/GRP-07/SCN-E4-TIME/run_0N/run_manifest.json` dan `ground_truth_manifest.json`; `experiments/results/GRP-07/multi_env_consolidation_manifest.json`
- **Valid / Quarantine Output:** `06-TIMELINESS/GRP-07/SCN-E4-TIME/run_0N/valid_output.json`, `quarantine_output.json`
- **Result JSON / Summary CSV:** `experiments/results/GRP-07/experiment_results.json`, `experiment_summary.csv`; `07-QUALITY-SCORE/GRP-07/scenario_statistics.csv`
- **Full-Stack (terpisah):** `experiments/results_fullstack/GRP-07/SCN-E4-TIME/run_01/` dan `fullstack_run_summary.csv`
- **Log / Screenshot:** `execution_log.txt` pada tiap folder run; screenshot anggota `member_M1..M4/02..05-*`
