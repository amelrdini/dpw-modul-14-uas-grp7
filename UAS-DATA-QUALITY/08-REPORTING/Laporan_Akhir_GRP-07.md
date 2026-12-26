# Laporan_Akhir_GRP-07

# LAPORAN AKHIR EKSPERIMEN UAS DATA QUALITY — CAMPUSFLOW

> Seluruh angka, checksum, dan tabel dalam laporan ini berasal dari hasil eksekusi aktual kelompok GRP-07 (`experiments/results/GRP-07/`, `experiments/results_fullstack/GRP-07/`, `07-QUALITY-SCORE/GRP-07/`) setelah konsolidasi `uas-merge.ps1`. Skor yang belum sah dihitung ditulis apa adanya (`BLOCKED_PENDING_LECTURER_APPROVAL` / `NOT_AVAILABLE`).
> 

---

## 1. Identitas Kelompok & Informasi Reproduksibilitas

- **Group ID:** `GRP-07`
- **Tanggal Pelaksanaan:** tanggal transaksi Dataset B `2026-11-28`; eksekusi run `2026-12-11` s.d. `2026-12-14` (UTC); konsolidasi `2026-12-15`.
- **Generation Seed & Formula Version:** `202607` | `peixoto2025-v1`, `configuration_checksum` = `52cda3cbb7281e4a0cdc0c1dd69e1b65d4ab260340d2019b3862bdae2375350e` (`config_approval_status` = `PENDING_LECTURER_APPROVAL`)
- **Daftar Anggota (4 Mahasiswa):**
    1. `3324600004 — Dhini Fita Amanda` (M2)
    2. `3324600014 — Zerlina Ardelia Risdafari Sajida` (M3)
    3. `3324600017 — Shafa Maulida Fauza Dzia` (M4)
    4. `3324600021 — Amelia Rahmadini` (M1, koordinator konsolidasi)

---

## 2. Dataset Identity & Checksum (Dataset A & Dataset B)

| Atribut | Dataset A (Common Control) | Dataset B (Group-Generated) |
| --- | --- | --- |
| **Dataset ID** | `seed_csv_l1` (`DS-CTRL-500`) | `DS-GRP-07` |
| **Lokasi File** | `1. Data Source & Ingestion/data/batch/canteen_transactions_seed.csv` | `01-ENVIRONMENT/generated/GRP-07/GRP-07_DS-GRP-07.csv` |
| **Jumlah Record** | `500` | `500` (500 `transaction_id` unik) |
| **Tanggal Transaksi** | `2026-11-21` | `2026-11-28` |
| **Generation Seed** | *(Statis)* | `202607` |
| **Raw File SHA-256** | `4c76492c66757744f02203c9819d37344fbbd5baaec9af826461adf611828494` | `ec0550495517229b2146609fe795fdd160a8a617a5e1bc56886d09ad2c0bc5c4` |
| **Canonical SHA-256** | `43b9293f72c668c5e6b51eccd3e35520ab3b06c961517be7e4acaa650ecc3d54` | `0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4` |

Raw SHA-256 Dataset B identik pada keempat anggota (`06-SHA256-Dataset-B.txt` M1–M4). `dataset_checksum` (canonical) identik pada seluruh 30 run dan `dataset_immutability_verified = true` sebelum dan sesudah eksekusi.

---

## 3. Environment Verification & Experiment Execution Summary

- **Hasil `uas-preflight.ps1`:** setiap anggota melampirkan screenshot preflight (`02-preflight-*`). Bukti JSON: `01-ENVIRONMENT/preflight_GRP-07.json`. **Status: `PASS`, `onboarding_classification = READY` (dijalankan dengan `-CheckDocker`: Airflow API HEALTHY, dbt READY, `warehouse_exp_db` READY).**
- **Status Layanan / Mode Eksekusi:** 25 run Validation-Boundary dan 5 run Full-Stack dijalankan terdistribusi oleh empat operator pada mesin masing-masing, lalu dikonsolidasikan; statistik Validation dan evidence Full-Stack dipisahkan (`modes_strictly_separated_in_statistics = true`).
- **Ringkasan Eksekusi (`group_execution_summary.json`):** `planned_runs = 25`, `completed_runs = 25`, `failed_runs_count = 0`, `overall_status = COMPLETED`, `dataset_immutability_verified = true`. Full-Stack: 5 run `COMPLETED`, `production_db_untouched`, `warehouse_db` produksi tetap 238 baris pada seluruh run.

**Operator dan mesin (dari `multi_env_consolidation_manifest.json`):**

| Operator | Machine ID | Run Validation | Run Full-Stack |
| --- | --- | --- | --- |
| M1 | `HOST-fbace7b7fd` | 7 | 2 |
| M2 | `HOST-77382f260c`, `HOST-9094879203` | 6 | 1 |
| M3 | `HOST-cf7d41eb10` | 6 | 0 |
| M4 | `HOST-77382f260c`, `HOST-ba080d8490` | 6 | 1 |

---

## 4. Ringkasan Statistik Skenario E0–E4 (5 Repetisi)

Sumber: `07-QUALITY-SCORE/GRP-07/scenario_statistics.csv` (standar deviasi sampel, ddof = 1). Nilai `N/A` dipertahankan apa adanya.

| Scenario | Kategori | Metrik | Valid Runs | Mean | Std | Min | Max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `SCN-E0-BASE` | Validator | `quarantine_rate_percent` | 5 | 0.0 | 0.0 | 0.0 | 0.0 |
| `SCN-E0-BASE` | Validator | `recall` | 0 | N/A | N/A | N/A | N/A |
| `SCN-E0-BASE` | Validator | `precision` | 0 | N/A | N/A | N/A | N/A |
| `SCN-E0-BASE` | Validator | `f1_score` | 0 | N/A | N/A | N/A | N/A |
| `SCN-E0-BASE` | Dimensi kualitas | `completeness_rate` | 5 | 1.0 | 0.0 | 1.0 | 1.0 |
| `SCN-E0-BASE` | Dimensi kualitas | `post_quarantine_purity` | 5 | 1.0 | 0.0 | 1.0 | 1.0 |
| `SCN-E0-BASE` | Dimensi kualitas | `sla_breach_count` | 5 | 0.0 | 0.0 | 0.0 | 0.0 |
| `SCN-E1-ACC` | Validator | `quarantine_rate_percent` | 5 | 8.52 | 0.756307 | 7.4 | 9.2 |
| `SCN-E1-ACC` | Validator | `recall` | 5 | 0.56798 | 0.050413 | 0.4933 | 0.6133 |
| `SCN-E1-ACC` | Validator | `precision` | 5 | 1.0 | 0.0 | 1.0 | 1.0 |
| `SCN-E1-ACC` | Validator | `f1_score` | 5 | 0.7234 | 0.041701 | 0.6607 | 0.7603 |
| `SCN-E1-ACC` | Dimensi kualitas | `completeness_rate` | 5 | 1.0 | 0.0 | 1.0 | 1.0 |
| `SCN-E1-ACC` | Dimensi kualitas | `post_quarantine_purity` | 5 | 0.929215 | 0.007653 | 0.917927 | 0.936123 |
| `SCN-E1-ACC` | Dimensi kualitas | `sla_breach_count` | 5 | 0.0 | 0.0 | 0.0 | 0.0 |
| `SCN-E2-COMP` | Validator | `quarantine_rate_percent` | 5 | 10.59692 | 0.724675 | 9.5745 | 11.4583 |
| `SCN-E2-COMP` | Validator | `recall` | 5 | 1.0 | 0.0 | 1.0 | 1.0 |
| `SCN-E2-COMP` | Validator | `precision` | 5 | 1.0 | 0.0 | 1.0 | 1.0 |
| `SCN-E2-COMP` | Validator | `f1_score` | 5 | 1.0 | 0.0 | 1.0 | 1.0 |
| `SCN-E2-COMP` | Dimensi kualitas | `completeness_rate` | 5 | 0.9508 | 0.007694 | 0.94 | 0.96 |
| `SCN-E2-COMP` | Dimensi kualitas | `post_quarantine_purity` | 5 | 1.0 | 0.0 | 1.0 | 1.0 |
| `SCN-E2-COMP` | Dimensi kualitas | `sla_breach_count` | 5 | 0.0 | 0.0 | 0.0 | 0.0 |
| `SCN-E3-CONS` | Validator | `quarantine_rate_percent` | 5 | 0.0 | 0.0 | 0.0 | 0.0 |
| `SCN-E3-CONS` | Validator | `recall` | 5 | 0.0 | 0.0 | 0.0 | 0.0 |
| `SCN-E3-CONS` | Validator | `precision` | 0 | N/A | N/A | N/A | N/A |
| `SCN-E3-CONS` | Validator | `f1_score` | 0 | N/A | N/A | N/A | N/A |
| `SCN-E3-CONS` | Dimensi kualitas | `completeness_rate` | 5 | 1.0 | 0.0 | 1.0 | 1.0 |
| `SCN-E3-CONS` | Dimensi kualitas | `post_quarantine_purity` | 5 | 0.85 | 0.0 | 0.85 | 0.85 |
| `SCN-E3-CONS` | Dimensi kualitas | `sla_breach_count` | 5 | 0.0 | 0.0 | 0.0 | 0.0 |
| `SCN-E4-TIME` | Validator | `quarantine_rate_percent` | 5 | 0.0 | 0.0 | 0.0 | 0.0 |
| `SCN-E4-TIME` | Validator | `recall` | 5 | 0.0 | 0.0 | 0.0 | 0.0 |
| `SCN-E4-TIME` | Validator | `precision` | 0 | N/A | N/A | N/A | N/A |
| `SCN-E4-TIME` | Validator | `f1_score` | 0 | N/A | N/A | N/A | N/A |
| `SCN-E4-TIME` | Dimensi kualitas | `completeness_rate` | 5 | 1.0 | 0.0 | 1.0 | 1.0 |
| `SCN-E4-TIME` | Dimensi kualitas | `post_quarantine_purity` | 5 | 0.85 | 0.0 | 0.85 | 0.85 |
| `SCN-E4-TIME` | Dimensi kualitas | `sla_breach_count` | 5 | 75.0 | 0.0 | 75.0 | 75.0 |

---

## 5. Validator Performance Analysis (`E0`–`E4`)

Metrik ini mengukur kinerja classifier `BatchValidator`, bukan nilai WQS dimensi kualitas data.

- **E0 (Baseline):** 500 valid, 0 karantina pada 5 run; TNR = 1.0 dan FPR = 0.0. Precision, Recall, dan F1 bernilai N/A karena tidak ada fault yang diinjeksikan (TP+FN = 0).
- **E1 (Accuracy):** setiap run menginjeksikan 75 fault. Precision = 1.0 (tidak ada false positive), Recall mean 0.56798 (min 0.4933, max 0.6133), F1 mean 0.7234. Deteksi per jenis fault (jumlah 5 run):
    
    
    | Jenis fault | Diinjeksikan | Terkarantina | Tingkat deteksi |
    | --- | --- | --- | --- |
    | `E1_ARITHMETIC_TOTAL_MISMATCH` | 80 | 80 | 100.0% |
    | `E1_INVALID_ENUM` | 69 | 69 | 100.0% |
    | `E1_OUT_OF_RANGE_QTY` | 64 | 64 | 100.0% |
    | `E1_SEMANTIC_PRICE_MISMATCH` | 80 | 0 | 0.0% |
    | `E1_SEMANTIC_UNKNOWN_ITEM` | 82 | 0 | 0.0% |
    | **Total** | **375** | **213** | **56.8%** |
    
    Fault yang melanggar aturan di dalam satu baris (selisih total, qty di luar rentang, enum tidak valid) tertangkap 100%; fault semantik (item tidak dikenal, harga tidak sesuai katalog) lolos 100%.
    
- **E2 (Completeness):** Precision = Recall = F1 = 1.0 untuk fault `missing field` dan `missing value` pada record yang hadir. Record yang dihilangkan (`E2_RECORD_OMISSION`) tidak dapat dikarantina karena tidak ada. Quarantine rate mean 10.59692% (min 9.5745, max 11.4583) berada di sekitar gerbang 10%:
    
    
    | Run | Record masuk | Karantina | Rate (%) | Omisi | Branch / Pipeline |
    | --- | --- | --- | --- | --- | --- |
    | 1 | 480 | 55 | 11.4583 | 20 | INVALID / REJECTED |
    | 2 | 478 | 53 | 11.0879 | 22 | INVALID / REJECTED |
    | 3 | 474 | 49 | 10.3376 | 26 | INVALID / REJECTED |
    | 4 | 470 | 45 | 9.5745 | 30 | VALID / SUCCESS |
    | 5 | 475 | 50 | 10.5263 | 25 | INVALID / REJECTED |
    
    Empat run ditolak (`INVALID` / `REJECTED`) dan satu run (run 4, 9.5745%) diteruskan.
    
- **E3 (Consistency):** TP = 0 dan FN = 75 pada setiap run; Recall = 0.0, Precision dan F1 N/A (TP+FP = 0). Konflik nama stan/jurusan/menu dan duplikasi `transaction_id` seluruhnya lolos validator batas.
- **E4 (Timeliness):** TP = 0 dan FN = 75 pada setiap run; Recall = 0.0, Precision dan F1 N/A. `sla_breach_count` = 75 pada setiap run, seluruhnya tanpa karantina.

`confusion_matrix_accuracy` = 0.85 pada E3 dan E4 berasal dari 425 record bersih (TN), bukan dari kemampuan mendeteksi fault.

---

## 6. Data Quality Dimension Analysis

- **E0:** completeness_rate (Eq. 3), content_completeness_ratio (Eq. 2), eq7_completeness_ratio, dan post_quarantine_purity seluruhnya 1.0; omission_count 0; sla_breach_count 0.
- **E1:** completeness_rate 1.0 (tidak ada omisi). post_quarantine_purity mean 0.929215 (std 0.007653) karena sebagian fault semantik tetap berada di keluaran valid.
- **E2:** completeness_rate mean 0.9508; content_completeness_ratio mean 0.894031; eq7_completeness_ratio 0.85; omission_count mean 24.6 (std 3.847077, min 20.0, max 30.0); post_quarantine_purity 1.0 (keluaran valid bersih, tetapi lebih kecil dari input).
- **E3:** completeness 1.0; post_quarantine_purity 0.85 — 75 dari 500 record yang bermasalah tetap berada di keluaran valid.
- **E4:** completeness 1.0; post_quarantine_purity 0.85; sla_breach_count 75.0 per run.

---

## 7. Weighted Quality Score (`WQS`) Calculation & Interpretation

- **Status Konfigurasi (`score_manifest.json`):** `BLOCKED_PENDING_LECTURER_APPROVAL` (`config_approval_status = PENDING_LECTURER_APPROVAL`)
- **Referensi Sumber (`quality_score_summary.csv`):** `07-QUALITY-SCORE/GRP-07/quality_score_summary.csv`
- **Bobot & Formula:** bobot dimensi dan adaptasi pembilang akurasi CampusFlow menunggu persetujuan dosen, sehingga WQS **tidak dihitung** dan tidak ada angka WQS dalam laporan ini. Yang tersedia hanyalah rata-rata dimensi teramati per skenario:

| Skenario | Completeness (Eq. 3) | Content completeness (Eq. 2) | Eq. 7 | Post-quarantine purity | WQS | LWQS | QSD |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `SCN-E0-BASE` | 1.0 | 1.0 | 1.0 | 1.0 | BLOCKED_PENDING_LECTURER_APPROVAL | NOT_AVAILABLE | NOT_AVAILABLE |
| `SCN-E1-ACC` | 1.0 | 1.0 | 1.0 | 0.929215 | BLOCKED_PENDING_LECTURER_APPROVAL | NOT_AVAILABLE | NOT_AVAILABLE |
| `SCN-E2-COMP` | 0.9508 | 0.894031 | 0.85 | 1.0 | BLOCKED_PENDING_LECTURER_APPROVAL | NOT_AVAILABLE | NOT_AVAILABLE |
| `SCN-E3-CONS` | 1.0 | 1.0 | 1.0 | 0.85 | BLOCKED_PENDING_LECTURER_APPROVAL | NOT_AVAILABLE | NOT_AVAILABLE |
| `SCN-E4-TIME` | 1.0 | 1.0 | 1.0 | 0.85 | BLOCKED_PENDING_LECTURER_APPROVAL | NOT_AVAILABLE | NOT_AVAILABLE |

---

## 8. Longitudinal Analysis (`LWQS` & `QSD`)

- **Status (`score_manifest.json`):** `NOT_AVAILABLE` (LWQS) dan `NOT_AVAILABLE` (QSD).
- **Alasan:** 5 repetisi (`run_01`–`run_05`) dan skenario E0–E4 merupakan repeatability trials, bukan blok waktu historis berurutan; selain itu bobot, `historical_window_m`, dan `decay_parameter_beta` masih menunggu persetujuan dosen. Grafik longitudinal sengaja tidak dibuat.

---

## 9. Graphs & Evidence References

- **Grafik Skenario & Variasi Repetisi:**
    - `07-QUALITY-SCORE/GRP-07/figures/scenario_comparison.png` (`scenario_comparison_data.csv`)
    - `07-QUALITY-SCORE/GRP-07/figures/repetition_variation.png` (`repetition_variation_data.csv`)
- **Grafik Longitudinal:** status `NOT_AVAILABLE` (lihat bagian 8).
- **Evidence Full-Stack (terpisah dari statistik Validation):**

| Scenario | Operator | Mesin | Airflow | Durasi (s) | Valid | Invalid | Gold (`warehouse_exp_db`) | dbt PASS | `warehouse_db` produksi |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `SCN-E0-BASE` | M1 | `HOST-fbace7b7fd` | success | 548.141 | 500 | 0 | 473 | 57 | 238 |
| `SCN-E1-ACC` | M1 | `HOST-fbace7b7fd` | success | 470.159 | 457 | 43 | 434 | 57 | 238 |
| `SCN-E2-COMP` | M2 | `HOST-9094879203` | success | 8.889 | 425 | 55 | 0 | — | 238 |
| `SCN-E3-CONS` | SELF | `HOST-cf7d41eb10` | success | 208.629 | 500 | 0 | 458 | 57 | 238 |
| `SCN-E4-TIME` | M4 | `HOST-ba080d8490` | success | 186.933 | 500 | 0 | 473 | 57 | 238 |
- **Bundle & SHA-256 Archive:** `submissions/GRP-07_UAS_BUNDLE.zip` & `.sha256`

---

## 10. Limitations, Research Findings & Conclusions

**Tata kelola evidence.** Validation-Boundary (25 run) dipakai untuk statistik E0–E4; Full-Stack (5 run, R01 per skenario) hanya sebagai bukti integrasi dan tidak dicampur ke mean/std. `classifier_accuracy` mengukur akurasi klasifikasi validator, bukan Data Accuracy untuk WQS. Lima repetisi adalah repeatability trials, bukan deret waktu (LWQS/QSD = NOT_AVAILABLE).

**Temuan teknis dari data kelompok:**

1. Sebagian fault accuracy semantik lolos validator baris-tunggal: 162 dari 375 fault E1 (43.2%), seluruhnya `E1_SEMANTIC_UNKNOWN_ITEM` dan `E1_SEMANTIC_PRICE_MISMATCH`.
2. Fault consistency (E3) dan timeliness (E4) tidak terdeteksi sama sekali oleh validator batas: TP = 0 pada 10 dari 10 run, FN = 75 per run.
3. Gerbang karantina 10% menentukan branch pada E2: 4 run ditolak (10.34%–11.46%) dan 1 run diteruskan (9.57%), hanya karena variasi jumlah fault di sekitar ambang.
4. Pada Full-Stack E3, 500 record valid menghasilkan 458 baris gold, sedangkan E0 dan E4 menghasilkan 473 baris dari 500 record valid. Ada pengurangan jumlah baris di hilir pada semua run Full-Stack yang diteruskan, termasuk baseline, sehingga penyebabnya (misalnya deduplikasi `transaction_id`) belum dapat dipisahkan oleh data kelompok.
5. Fault timeliness (E4) mencapai tabel gold: 500 record valid menghasilkan 473 baris gold dan 57 dbt test PASS walau 75 record per run melanggar SLA. Kelulusan dbt test tidak otomatis menjamin seluruh dimensi kualitas terpenuhi.

**Keterbatasan pelaksanaan (dicatat apa adanya):**

- **Full-Stack E3 tercatat atas nama `SELF`.** Run dijalankan M3 tanpa opsi `--member-id M3`, sehingga `fullstack_runs` M3 tertulis 0 dan `SELF` 1 pada manifest konsolidasi. Percobaan pertama M3 gagal (`Timed out waiting for DAG run ... after 420s`); menurut keterangan M3, DAG di Gitea lokalnya masih versi lama. Hasil yang dilaporkan adalah percobaan berikutnya yang `COMPLETED`.
- **Mesin yang sama untuk M2 dan M4.** Enam run Validation M2 dan enam run Validation M4 tercatat pada `HOST-77382f260c`; menurut keterangan M2, eksekusi dilakukan di laptop M4. Ini menyimpang dari ketentuan satu mesin per anggota. Run Full-Stack M2 dan M4 tercatat pada mesin berbeda (`HOST-9094879203` dan `HOST-ba080d8490`).
- **Sifat bukti screenshot M2 dan M4.** Screenshot Validation (`03-*`) M2 dan M4 adalah rekap hasil pembacaan manifest arsip (`Completed=6/6 Failed=0`), bukan tangkapan layar saat eksekusi; screenshot preflight M2 bersumber dari log preflight Full-Stack historis. Bukti eksekusi aslinya adalah manifest dan `execution_log.txt` pada folder run.
- **Preflight.** `preflight_GRP-07.json` berstatus `READY` (dijalankan dengan `-CheckDocker`). Eksekusi Validation-Boundary sendiri tidak memerlukan Docker.
- **Jumlah run per anggota** mengikuti alokasi baku: M1 9, M2 7, M3 7, M4 7 (total 30).
- WQS/LWQS/QSD tidak dihitung (bagian 7–8).

**Informasi reproduksibilitas:** `dataset_id = DS-GRP-07`, `generation_seed = 202607`, `fault_injection_seed` per run tercatat pada `experiment_summary.csv` kolom `seed`, `formula_version = peixoto2025-v1`, `configuration_checksum = 52cda3cbb7281e4a0cdc0c1dd69e1b65d4ab260340d2019b3862bdae2375350e`, `experiment_matrix_checksum = cf06ec774f41582a7cc9f186455bd1dd7b91741fc2bcf469f2a59f803a0f0f69`, `score_manifest.json`.

**Ringkasan observasi empiris.** Dari 25 run Validation pada dataset 500 record: baseline bersih (0 karantina); validator menangkap 56.8% fault E1 dengan nol false positive, menangkap seluruh fault `missing field`/`missing value` pada E2 namun tidak dapat menangkap omisi, dan tidak menangkap satu pun dari 750 fault E3 dan E4 (75 per run × 10 run). Pada 5 run Full-Stack, Airflow berstatus `success` untuk seluruhnya, `warehouse_db` produksi tetap 238 baris, dan data yang lolos validator termasuk record yang melanggar SLA mencapai lapisan gold.
