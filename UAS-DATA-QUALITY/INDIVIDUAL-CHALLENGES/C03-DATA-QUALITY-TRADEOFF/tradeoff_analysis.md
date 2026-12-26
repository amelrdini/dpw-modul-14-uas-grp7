# CHALLENGE OBSERVATION & EXECUTION LOG (INDIVIDUAL) — C03 DATA QUALITY TRADE-OFF

- **Student ID (NIM):** `3324600021`
- **Nama:** Amelia Rahmadini
- **Group ID:** `GRP-07` | **Member Slot:** `M1`
- **Challenge ID:** `C03`
- **Tanggal & Waktu Eksekusi (UTC):** `2026-12-10T05:45:30Z` (sesuai `rejected_at` pada `quarantine_output.json` run E2 pertama)
- **Infrastruktur Lokal:** CampusFlow local copy (Docker Desktop, Python 3.12.10, Windows PowerShell)

## 1. Kondisi Awal & Perintah yang Dijalankan

Kondisi awal: Dataset B resmi GRP-07 (500 record, `canonical_records_sha256 = 0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4`). Output challenge ditulis ke folder terisolasi `INDIVIDUAL-CHALLENGES/C03-DATA-QUALITY-TRADEOFF/work/`, bukan ke folder eksperimen kelompok.

```powershell
python -m experiments.run_experiment --group-id GRP-07 --dataset-path "UAS-DATA-QUALITY\01-ENVIRONMENT\generated\GRP-07\GRP-07_DS-GRP-07.csv" --scenario E2 --repetitions 5 --mode validation --output-root "UAS-DATA-QUALITY\INDIVIDUAL-CHALLENGES\C03-DATA-QUALITY-TRADEOFF\work" --member-id M1

python -m experiments.run_experiment --group-id GRP-07 --dataset-path "UAS-DATA-QUALITY\01-ENVIRONMENT\generated\GRP-07\GRP-07_DS-GRP-07.csv" --scenario E4 --repetitions 5 --mode validation --output-root "UAS-DATA-QUALITY\INDIVIDUAL-CHALLENGES\C03-DATA-QUALITY-TRADEOFF\work" --member-id M1 --resume
```

Kedua perintah selesai dengan `Completed=5/5 Failed=0 DatasetImmutable=True`.

![Run E2 (5 repetisi)](evidence/c03-01-run-e2.jpeg)

![Run E4 (5 repetisi, dengan --resume)](evidence/c03-02-run-e4.jpeg)

Karena kedua perintah di atas menulis ke folder yang sama, `work/GRP-07/experiment_summary.csv` ditimpa oleh run E4 dan hanya memuat baris E4. Agar ringkasan E2 (termasuk kolom `completeness_rate`) tersedia dalam bentuk CSV, E2 dijalankan ulang ke folder terpisah `work_e2` dengan perintah berikut. Hasilnya sama dengan run E2 pertama karena seed injeksi diturunkan otomatis dari grup, skenario, dan nomor run.

```powershell
python -m experiments.run_experiment --group-id GRP-07 --dataset-path "UAS-DATA-QUALITY\01-ENVIRONMENT\generated\GRP-07\GRP-07_DS-GRP-07.csv" --scenario E2 --repetitions 5 --mode validation --output-root "UAS-DATA-QUALITY\INDIVIDUAL-CHALLENGES\C03-DATA-QUALITY-TRADEOFF\work_e2" --member-id M1
```

Selesai dengan `Completed=5/5 Failed=0 DatasetImmutable=True`. Hash mentah Dataset B tetap `ec0550495517229b2146609fe795fdd160a8a617a5e1bc56886d09ad2c0bc5c4` setelah run.

![Ringkasan E2 dari experiment_summary.csv di work_e2](evidence/c03-07-e2-summary-csv.jpeg)

## 2. Expected vs Actual Result

- **Expected (spesifikasi C03):** pada E2, quarantine rate bervariasi antar repetisi sehingga sebagian run melewati gerbang 10% dan sebagian ditolak, walaupun profil fault sama (15%). Pada E4, quarantine rate 0% dan run tetap diteruskan.
- **Actual:**

| Skenario | Run | Diamati | Valid | Karantina | Quarantine rate (%) | Gerbang 10% | Omisi | Recall |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :---: | :---: |
| E2 | 1 | 480 | 425 | 55 | 11.46 | INVALID (ditolak) | 20 | 1.0 |
| E2 | 2 | 478 | 425 | 53 | 11.09 | INVALID (ditolak) | 22 | 1.0 |
| E2 | 3 | 474 | 425 | 49 | 10.34 | INVALID (ditolak) | 26 | 1.0 |
| E2 | 4 | 470 | 425 | 45 | **9.57** | **VALID (lolos)** | 30 | 1.0 |
| E2 | 5 | 475 | 425 | 50 | 10.53 | INVALID (ditolak) | 25 | 1.0 |
| E4 | 1 | 500 | 500 | 0 | 0.00 | VALID (lolos) | 0 | 0.0 |
| E4 | 2 | 500 | 500 | 0 | 0.00 | VALID (lolos) | 0 | 0.0 |
| E4 | 3 | 500 | 500 | 0 | 0.00 | VALID (lolos) | 0 | 0.0 |
| E4 | 4 | 500 | 500 | 0 | 0.00 | VALID (lolos) | 0 | 0.0 |
| E4 | 5 | 500 | 500 | 0 | 0.00 | VALID (lolos) | 0 | 0.0 |

Kolom "Gerbang 10%" dihitung dengan aturan pada spesifikasi C03: quarantine rate lebih dari 10% berarti ditolak. Hasilnya sama dengan kolom `branch_decision` pada `work_e2/GRP-07/experiment_summary.csv` (INVALID untuk run 1, 2, 3, 5 dan VALID untuk run 4).

Hubungan `quarantine_rate` dan `completeness_rate` pada E2 (dari `experiment_summary.csv`):

| Run | Diamati | Omisi | `completeness_rate` | `quarantine_rate_percent` | `branch_decision` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 480 | 20 | 0.96 | 11.4583 | INVALID |
| 2 | 478 | 22 | 0.956 | 11.0879 | INVALID |
| 5 | 475 | 25 | 0.95 | 10.5263 | INVALID |
| 3 | 474 | 26 | 0.948 | 10.3376 | INVALID |
| 4 | 470 | 30 | 0.94 | 9.5745 | VALID |

Diurutkan dari kelengkapan tertinggi ke terendah, quarantine rate ikut turun: semakin rendah `completeness_rate`, semakin rendah `quarantine_rate`.

![Tabel 5 run E2 dan 5 run E4](evidence/c03-03-tabel-e2-e4.jpeg)

Ringkasan E2: rata-rata quarantine rate 10.60% (rentang 9.57%–11.46%); 4 dari 5 run ditolak dan 1 run lolos.

## 3. Penjelasan Singkat & Diagnosis / Trade-off

### 3.1 Mengapa quarantine rate E2 berbeda antar repetisi

Setiap run E2 menyuntikkan 75 fault (15% dari 500), tetapi komposisinya berbeda:

| Run | `E2_RECORD_OMISSION` | `E2_MISSING_FIELD` | `E2_MISSING_VALUE` | Total fault | Record dikarantina (field + value) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 20 | 24 | 31 | 75 | 55 |
| 2 | 22 | 20 | 33 | 75 | 53 |
| 3 | 26 | 27 | 22 | 75 | 49 |
| 4 | 30 | 22 | 23 | 75 | 45 |
| 5 | 25 | 21 | 29 | 75 | 50 |

![Komposisi fault E2 per run](evidence/c03-04-komposisi-e2.jpeg)

Jumlah record dikarantina tiap run sama dengan `MISSING_FIELD` + `MISSING_VALUE` (misalnya run 1: 24 + 31 = 55). Artinya, record yang **dihilangkan** (`RECORD_OMISSION`) tidak pernah sampai ke validator sehingga tidak dapat dikarantina. Makin banyak omisi, makin sedikit record bermasalah yang tersisa untuk dikarantina, dan quarantine rate (karantina dibagi record yang diamati) turun. Run 4 memiliki omisi terbanyak (30) sekaligus karantina paling sedikit (45), sehingga turun ke 9.57% dan lolos gerbang.

Contoh record yang dikarantina (run_01): `TXN-20261128-F2N0L`, field `item_name` hilang, pesan *Field required* (tipe `missing`). `valid_output` run_01 berisi 425 record dan `quarantine_output` 55 record.

![Contoh valid_output dan quarantine_output run E2](evidence/c03-05-valid-quarantine-e2.jpeg)

### 3.2 Gerbang 10% bisa meloloskan data yang kurang lengkap

Run 4 dinyatakan layak (VALID) padahal 30 dari 500 transaksi hilang (`completeness_rate` = 0.94 pada `experiment_summary.csv`), yaitu run dengan data paling tidak lengkap dari lima repetisi. Gerbang yang hanya melihat quarantine rate tidak melihat baris yang hilang karena baris tersebut tidak ada untuk diperiksa. Recall E2 bernilai 1.0 pada semua run: semua record cacat yang diamati tertangkap. Metrik record-level itu dihitung atas record yang diamati, sehingga kehilangan baris tidak tercermin di sana ; kehilangan baris tercermin pada `completeness_rate` (0.94 sampai 0.96), bukan pada recall.

### 3.3 Sensitivitas threshold (dihitung dari tabel di atas)

| Threshold | Run E2 yang ditolak | Keterangan |
| :---: | :---: | :--- |
| 9.5% | 5 dari 5 | terlalu ketat: semua batch ditolak, termasuk run yang hanya berbeda tipis |
| 10% (saat ini) | 4 dari 5 | keputusan sangat bergantung pada komposisi acak fault |
| 11% | 2 dari 5 | run dengan karantina 10.34%–10.53% ikut lolos |
| 12% | 0 dari 5 | terlalu longgar: semua batch lolos |

Threshold yang lebih ketat mengurangi data cacat yang lolos, tetapi menaikkan penolakan batch (false rejection). Threshold yang longgar menurunkan penolakan, tetapi data tidak lengkap ikut lolos. Karena variasi antar repetisi hanya sekitar 2 poin persen (9.57%–11.46%), threshold yang dekat dengan rata-rata (10.60%) menghasilkan keputusan yang tidak stabil.

### 3.4 E4: karantina 0% tetapi data terlambat tetap lolos

Pada kelima run E4, karantina bernilai 0 dan seluruh 500 record dinyatakan valid. Namun ringkasan timeliness mencatat **75 pelanggaran SLA di setiap run**:

| Run | On time | Future event violation | Simulated delayed arrival violation | SLA breach |
| :---: | :---: | :---: | :---: | :---: |
| 1 | 425 | 23 | 52 | 75 |
| 2 | 425 | 28 | 47 | 75 |
| 3 | 425 | 21 | 54 | 75 |
| 4 | 425 | 34 | 41 | 75 |
| 5 | 425 | 33 | 42 | 75 |

![Ringkasan SLA E4 per run](evidence/c03-06-e4-sla.jpeg)

Record dengan stempel waktu di masa depan atau kedatangan terlambat tetap valid secara skema dan nilai, sehingga validator tidak menolaknya (recall 0.0). Quarantine rate 0% di sini **tidak berarti** data sesuai SLA: 15% record melanggar ketepatan waktu tetapi masuk ke data valid.

### 3.5 Kesimpulan dan usulan

- Gerbang berbasis quarantine rate saja bersifat sebagian-buta: tidak melihat baris yang hilang (E2) dan tidak melihat pelanggaran waktu (E4).
- Usulan (bukan kebijakan resmi proyek): tambahkan pemeriksaan kelengkapan terpisah (jumlah diamati dibanding jumlah yang diharapkan) dan pemeriksaan SLA/timeliness terpisah di samping gerbang karantina, lalu tetapkan threshold masing-masing berdasarkan toleransi bisnis.

## 4. Referensi Bukti & Checksum

- **Log / Artifact Path:**
  - `INDIVIDUAL-CHALLENGES/C03-DATA-QUALITY-TRADEOFF/work_e2/GRP-07/experiment_summary.csv` (ringkasan E2 lima run, termasuk `completeness_rate` dan `branch_decision`)
  - `INDIVIDUAL-CHALLENGES/C03-DATA-QUALITY-TRADEOFF/work/GRP-07/experiment_summary.csv` (berisi ringkasan run terakhir, yaitu E4, karena tertimpa; data E2 pada folder ini dibaca dari `experiment_result.json` tiap run)
  - `INDIVIDUAL-CHALLENGES/C03-DATA-QUALITY-TRADEOFF/work/GRP-07/group_execution_summary.json`
  - `INDIVIDUAL-CHALLENGES/C03-DATA-QUALITY-TRADEOFF/work/GRP-07/SCN-E2-COMP/run_01 .. run_05/` (`experiment_result.json`, `execution_log.txt`, `valid_output.json`, `quarantine_output.json`)
  - `INDIVIDUAL-CHALLENGES/C03-DATA-QUALITY-TRADEOFF/work/GRP-07/SCN-E4-TIME/run_01 .. run_05/`
  - `INDIVIDUAL-CHALLENGES/C03-DATA-QUALITY-TRADEOFF/evidence/` (screenshot)
- **Checksum / Hash:** `canonical_records_sha256` Dataset B: `0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4` (`generation_seed = 202607`).
