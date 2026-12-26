# INDIVIDUAL CHALLENGE SUMMARY — `3324600021 (Amelia Rahmadini)`

- **Group ID:** `GRP-07` | **Member Role:** `M1`
- **Tanggal Penyelesaian:** `2026-12-10`
- **Status Kesiapan Random Demonstration:** `SIAP UNTUK SEMUA C01–C04`

---

## Ringkasan Pelaksanaan C01–C04 (Infrastruktur Lokal Sendiri)

| Challenge | Judul | Status Eksekusi | Path Bukti Utama | Temuan Kunci & Checksum / Angka Aktual |
| :---: | :--- | :---: | :--- | :--- |
| **C01** | Fault Diagnosis | `DONE` | `C01-FAULT-DIAGNOSIS/diagnosis_report.md`, `C01-FAULT-DIAGNOSIS/work/GRP-07/`, `C01-FAULT-DIAGNOSIS/evidence/` | E1: recall 0.5733 (TP 43, FN 32, FP 0); fault aritmetika, qty, dan enum tertangkap, item tidak terdaftar dan harga katalog lolos. E3: karantina 0, recall 0.0, FN 75. Komponen terdampak: `BatchValidator` (validasi per baris) dan quarantine writer. |
| **C02** | Pipeline Recovery | `DONE` | `C02-PIPELINE-RECOVERY/recovery_log.md`, `C02-PIPELINE-RECOVERY/preflight_before/`, `C02-PIPELINE-RECOVERY/work/GRP-07/group_execution_summary.json`, `C02-PIPELINE-RECOVERY/evidence/` | Preflight `-CheckDocker`: READY (13 container aktif, Airflow API sehat, dbt tersedia, `warehouse_exp_db` siap). `--resume`: `run_04` COMPLETED, `run_01`/`02`/`03`/`05` SKIPPED_ALREADY_COMPLETED. `warehouse_db` (baseline 238 baris dari `init-warehouse-baseline.sql` dosen): jumlah baris `gold.fct_canteen_transactions` 238 sebelum dan 238 sesudah recovery. |
| **C03** | Data Quality Trade-off | `DONE` | `C03-DATA-QUALITY-TRADEOFF/tradeoff_analysis.md`, `C03-DATA-QUALITY-TRADEOFF/work/GRP-07/`, `C03-DATA-QUALITY-TRADEOFF/work_e2/GRP-07/`, `C03-DATA-QUALITY-TRADEOFF/evidence/` | E2: quarantine rate 9.57%–11.46% (rata-rata 10.60%); 4 dari 5 run ditolak gerbang 10%, run 4 (omisi terbanyak, 30; `completeness_rate` 0.94) lolos di 9.57%. Makin rendah completeness, makin rendah quarantine rate. E4: karantina 0% pada semua run, tetapi 75 pelanggaran SLA di setiap run. |
| **C04** | Reproducibility | `DONE` | `C04-REPRODUCIBILITY/reproducibility_report.md`, `C04-REPRODUCIBILITY/run_seedA_1/`, `run_seedA_2/`, `run_seedB/`, `C04-REPRODUCIBILITY/evidence/` | Seed A (202607) dua run: canonical SHA-256 `0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4`, identik dengan Dataset B resmi. Seed B (202707): `481cc2d9535d96c560bf1aed3a157803836a991b079aa78fdc33fb0d10de38d2`, berbeda. `group_config.json` tidak berubah. |

---

## Refleksi Teknis Singkat per Challenge

1. **C01 (Fault Diagnosis):** Pada E1 validator menangkap 43 dari 75 fault (recall 0.5733), yaitu fault yang dapat dicek dari satu record (total tidak cocok, qty di luar rentang, enum tidak valid). Fault semantik (item tidak terdaftar dan harga tidak sesuai katalog) lolos karena validator tidak mencocokkan record dengan katalog. Pada E3 seluruh 75 fault lolos (recall 0.0) karena konflik antar-data memerlukan pembandingan lintas record atau data referensi.
2. **C02 (Pipeline Recovery):** Setelah `run_manifest.json` milik `run_04` dihapus, `--resume` hanya menjalankan ulang `run_04` dan melewati empat run lainnya, sementara hash dataset sebelum dan sesudah sama. Recovery berjalan dengan `--mode validation` pada folder terisolasi sehingga tidak menulis ke database, dan jumlah baris `gold.fct_canteen_transactions` tetap 238 sebelum dan sesudah. Penyimpangan prosedur (tidak menjalankan `up -d --no-build` karena `airflow-init` gagal pada `chmod` di bind-mount Windows) dicatat di `recovery_log.md`.
3. **C03 (Data Quality Trade-off):** Pada E2, gerbang 10% menghasilkan keputusan berbeda antar repetisi dengan profil fault yang sama, karena baris yang dihilangkan tidak pernah sampai ke validator sehingga makin banyak omisi makin rendah quarantine rate. Pada E4, karantina 0% tidak berarti data sesuai SLA karena 75 record melanggar ketepatan waktu tetapi tetap lolos sebagai valid.
4. **C04 (Reproducibility):** Dua run dengan seed 202607 menghasilkan `canonical_records_sha256` yang identik dengan Dataset B resmi, sedangkan seed 202707 menghasilkan hash berbeda dengan tetap 500 record valid. Ini membuktikan generator bersifat deterministik terhadap seed, sehingga seluruh anggota kelompok dapat memperoleh dataset yang sama selama konfigurasi identik.
