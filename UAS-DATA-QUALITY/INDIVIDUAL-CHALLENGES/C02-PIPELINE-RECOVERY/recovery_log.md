# CHALLENGE OBSERVATION & EXECUTION LOG (INDIVIDUAL) — C02 PIPELINE RECOVERY

- **Student ID (NIM):** `3324600021`
- **Nama:** Amelia Rahmadini
- **Group ID:** `GRP-07` | **Member Slot:** `M1`
- **Challenge ID:** `C02`
- **Tanggal & Waktu Eksekusi (UTC):** `2026-12-13T03:31Z` (perkiraan dari waktu tulis berkas `run_04` pada screenshot, 10:31 waktu lokal UTC+7)
- **Infrastruktur Lokal:** CampusFlow local copy (Docker Desktop, Python 3.12.10, Windows PowerShell)

## 1. Kondisi Awal & Perintah yang Dijalankan

### 1.1 Kondisi awal `warehouse_db`

Sebelum challenge, `warehouse_db` telah diisi dengan baseline resmi dari berkas `init-warehouse-baseline.sql` yang disediakan dosen (dump `warehouse_db` dan DDL `warehouse_exp_db`). Jumlah baris tabel fakta dihitung sebelum recovery:

```powershell
docker compose -p dpw-p14-campusflow exec -T postgres psql -U warehouse_user -d warehouse_db -t -A -c "SELECT COUNT(*) FROM gold.fct_canteen_transactions;"
```

Hasil: **238**.

![Jumlah baris warehouse_db sebelum recovery](evidence/c02-01-warehouse-before.jpeg)

### 1.2 Inspeksi pra-recovery

```powershell
docker ps --format "table {{.Names}}\t{{.Status}}"
powershell -ExecutionPolicy Bypass -File "UAS-DATA-QUALITY\scripts\uas-preflight.ps1" -CheckDocker -StudentUasRoot "UAS-DATA-QUALITY\INDIVIDUAL-CHALLENGES\C02-PIPELINE-RECOVERY\preflight_before"
```

Hasil: seluruh pemeriksaan `[PASS]`, `Docker CampusFlow containers aktif: 13`, `Airflow API healthcheck OK`, toolchain dbt tersedia di `airflow-scheduler`, database terisolasi `warehouse_exp_db` siap, klasifikasi mesin **READY**. Bukti JSON: `preflight_before/01-ENVIRONMENT/preflight_GRP-07.json`.

![Status container dan preflight sebelum recovery](evidence/c02-02-preflight-before.jpeg)

### 1.3 Simulasi gangguan terkontrol

Menjalankan E0 lima repetisi pada folder terisolasi `C02-PIPELINE-RECOVERY/work/`, lalu menghapus **hanya** `run_manifest.json` milik `run_04`:

```powershell
python -m experiments.run_experiment --group-id GRP-07 --dataset-path "UAS-DATA-QUALITY\01-ENVIRONMENT\generated\GRP-07\GRP-07_DS-GRP-07.csv" --scenario E0 --repetitions 5 --mode validation --output-root "UAS-DATA-QUALITY\INDIVIDUAL-CHALLENGES\C02-PIPELINE-RECOVERY\work" --member-id M1

Remove-Item "UAS-DATA-QUALITY\INDIVIDUAL-CHALLENGES\C02-PIPELINE-RECOVERY\work\GRP-07\SCN-E0-BASE\run_04\run_manifest.json" -Force
```

Run E0 selesai dengan `Completed=5/5 Failed=0 DatasetImmutable=True`. Daftar isi `run_04` sebelum penghapusan memuat `run_manifest.json` (2872 byte); sesudah penghapusan, berkas itu tidak ada sementara berkas lain (`execution_log.txt`, `experiment_result.json`, `ground_truth_manifest.json`, `injected_dataset.json`, `quarantine_output.json`, `valid_output.json`) tetap ada.

![Run E0 lima repetisi](evidence/c02-03-run-e0.jpeg)

![run_04 sebelum dan sesudah manifest dihapus](evidence/c02-04-hapus-run04.jpeg)

### 1.4 Pemulihan dengan `--resume`

```powershell
python -m experiments.run_experiment --group-id GRP-07 --dataset-path "UAS-DATA-QUALITY\01-ENVIRONMENT\generated\GRP-07\GRP-07_DS-GRP-07.csv" --scenario E0 --repetitions 5 --mode validation --output-root "UAS-DATA-QUALITY\INDIVIDUAL-CHALLENGES\C02-PIPELINE-RECOVERY\work" --member-id M1 --resume
Get-Content "UAS-DATA-QUALITY\INDIVIDUAL-CHALLENGES\C02-PIPELINE-RECOVERY\work\GRP-07\group_execution_summary.json"
```

Hasil `group_execution_summary.json`: `planned_runs = 5`, `completed_runs = 5`, `failed_runs_count = 0`, `overall_status = COMPLETED`, `dataset_immutability_verified = true`.

![Pemulihan dengan --resume dan group_execution_summary.json](evidence/c02-05-resume.jpeg)

### 1.5 Verifikasi pasca-recovery

```powershell
docker compose -p dpw-p14-campusflow exec -T postgres psql -U warehouse_user -d warehouse_db -t -A -c "SELECT COUNT(*) FROM gold.fct_canteen_transactions;"
```

Hasil: **238**, sama dengan sebelum recovery.

![Jumlah baris warehouse_db sesudah recovery](evidence/c02-06-warehouse-after.jpeg)

## 2. Expected vs Actual Result

| Aspek | Expected (spesifikasi C02) | Actual (GRP-07) |
| :--- | :--- | :--- |
| Container aktif saat preflight | `ACTIVE_CONTAINERS=13` | 13 container aktif |
| Airflow API | sehat | `Airflow API healthcheck OK` |
| Toolchain dbt | tersedia | tersedia di `airflow-scheduler` (tidak perlu pemulihan dbt) |
| Klasifikasi mesin | READY | **READY** |
| Hasil `--resume` | 4 run `SKIPPED_ALREADY_COMPLETED`, tepat `run_04` dipulihkan | `run_01`, `run_02`, `run_03`, `run_05` = `SKIPPED_ALREADY_COMPLETED`; `run_04` = `COMPLETED` |
| Run gagal | 0 | `failed_runs_count = 0`, `overall_status = COMPLETED` |
| Dataset tidak berubah | terverifikasi | `dataset_immutability_verified = true`; hash mentah `ec0550495517229b2146609fe795fdd160a8a617a5e1bc56886d09ad2c0bc5c4` dan hash canonical `0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4` sama sebelum dan sesudah |
| `warehouse_db` pasca-recovery | utuh, 238 baris | **238** sebelum dan **238** sesudah recovery |

## 3. Penjelasan Singkat & Diagnosis / Trade-off

### 3.1 Penyimpangan dari prosedur

**Langkah `docker compose up -d --no-build` tidak dijalankan.** Stack sudah menyala dan sehat. Pada lingkungan Windows ini, menjalankan perintah itu memicu ulang `airflow-init` yang selalu gagal (`exit 1`) karena `PermissionError: [Errno 1] Operation not permitted` saat `os.chmod` pada `simple_auth_manager_passwords.json` di bind-mount Windows. Empat service Airflow dinyalakan dengan `docker compose up -d --no-deps airflow-api-server airflow-scheduler airflow-dag-processor airflow-triggerer`. Penyimpangan ini tidak mengubah volume atau data.

### 3.2 Hasil

Recovery bersifat tepat sasaran: hanya `run_04` yang dijalankan ulang, empat run lain dilewati. Seluruh recovery berlangsung di folder terisolasi `C02-PIPELINE-RECOVERY/work/` dengan `--mode validation`, yang tidak menulis ke database. Jumlah baris `gold.fct_canteen_transactions` pada `warehouse_db` sebelum dan sesudah recovery sama (238), dan hash dataset sebelum dan sesudah sama, sehingga recovery tidak menimbulkan efek samping pada baseline.

## 4. Jawaban Pertanyaan Demonstrasi

**Mengapa `-Force` tidak dianjurkan saat recovery run yang terputus di tengah batch?**
Spesifikasi C02 menyebut `-Force` sebagai kondisi gagal. `-Force` memaksa eksekusi ulang tanpa memanfaatkan status run yang sudah selesai, sehingga run sukses berisiko tertimpa. `--resume` memeriksa status tiap run dan melewati yang sudah `COMPLETED`: pada percobaan ini empat run dilewati dan hanya `run_04` dipulihkan.

**Apa perbedaan `uas-preflight.ps1` biasa vs `-CheckDocker`?**
Preflight biasa memeriksa konfigurasi kelompok, integritas file terkunci dan Dataset A, versi Python dan pydantic, serta ruang disk. Dengan `-CheckDocker` ditambah pemeriksaan stack: jumlah container CampusFlow aktif, healthcheck Airflow API, ketersediaan toolchain dbt di `airflow-scheduler`, dan kesiapan database terisolasi `warehouse_exp_db`.

**Bagaimana memverifikasi recovery tidak mencemari `warehouse_db`?**
Jumlah baris `gold.fct_canteen_transactions` dihitung sebelum dan sesudah recovery dengan perintah yang sama: 238 dan 238. Recovery dijalankan dengan `--mode validation` pada folder terisolasi `C02-PIPELINE-RECOVERY/work/`, yang tidak menulis ke database, dan hash dataset (mentah dan canonical) sama sebelum dan sesudah.

**Jika dbt hilang setelah container `airflow-scheduler` dibuat ulang, bagaimana memulihkannya tanpa rebuild image?**
Jalankan `docker compose exec -T airflow-scheduler uv tool install --with dbt-postgres dbt-core --python 3.12`, lalu ulangi preflight `-CheckDocker` untuk memastikan statusnya kembali READY. Tidak ada rebuild image dan tidak ada `docker compose down -v`.

## 5. Referensi Bukti & Checksum

- **Log / Artifact Path:**
  - `INDIVIDUAL-CHALLENGES/C02-PIPELINE-RECOVERY/preflight_before/01-ENVIRONMENT/preflight_GRP-07.json`
  - `INDIVIDUAL-CHALLENGES/C02-PIPELINE-RECOVERY/work/GRP-07/group_execution_summary.json`
  - `INDIVIDUAL-CHALLENGES/C02-PIPELINE-RECOVERY/work/GRP-07/SCN-E0-BASE/run_01 .. run_05/`
  - `INDIVIDUAL-CHALLENGES/C02-PIPELINE-RECOVERY/evidence/` (screenshot)
- **Checksum / Hash:**
  - Hash mentah Dataset B: `ec0550495517229b2146609fe795fdd160a8a617a5e1bc56886d09ad2c0bc5c4`
  - `canonical_records_sha256`: `0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4` (`generation_seed = 202607`)
