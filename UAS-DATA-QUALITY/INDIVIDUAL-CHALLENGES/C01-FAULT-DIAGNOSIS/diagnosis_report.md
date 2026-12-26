# CHALLENGE OBSERVATION & EXECUTION LOG (INDIVIDUAL) — C01 FAULT DIAGNOSIS

- **Student ID (NIM):** `3324600021`
- **Nama:** Amelia Rahmadini
- **Group ID:** `GRP-07` | **Member Slot:** `M1`
- **Challenge ID:** `C01`
- **Tanggal & Waktu Eksekusi (UTC):** `2026-12-10T05:06:12Z` (sesuai `execution_log.txt` run E1)
- **Infrastruktur Lokal:** CampusFlow local copy (Docker Desktop, Python 3.12.10, Windows PowerShell)

## 1. Kondisi Awal & Perintah yang Dijalankan

Kondisi awal: `group_config.json` GRP-07 valid dan Dataset B resmi (500 record, `canonical_records_sha256 = 0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4`) tersedia di `01-ENVIRONMENT/generated/GRP-07/`. Output challenge ditulis ke folder terisolasi `INDIVIDUAL-CHALLENGES/C01-FAULT-DIAGNOSIS/work/`, bukan ke folder eksperimen kelompok.

```powershell
python -m experiments.run_experiment --group-id GRP-07 --dataset-path "UAS-DATA-QUALITY\01-ENVIRONMENT\generated\GRP-07\GRP-07_DS-GRP-07.csv" --scenario E1 --repetitions 1 --mode validation --output-root "UAS-DATA-QUALITY\INDIVIDUAL-CHALLENGES\C01-FAULT-DIAGNOSIS\work" --member-id M1

python -m experiments.run_experiment --group-id GRP-07 --dataset-path "UAS-DATA-QUALITY\01-ENVIRONMENT\generated\GRP-07\GRP-07_DS-GRP-07.csv" --scenario E3 --repetitions 1 --mode validation --output-root "UAS-DATA-QUALITY\INDIVIDUAL-CHALLENGES\C01-FAULT-DIAGNOSIS\work" --member-id M1 --resume
```

Kedua run selesai dengan status `COMPLETED` (Completed=1/1, Failed=0, DatasetImmutable=True).

![Run E1 selesai](evidence/c01-01-run-e1.jpeg)

![Run E3 selesai (dengan --resume)](evidence/c01-02-run-e3.jpeg)

Inspeksi hasil dilakukan dengan membaca `experiment_result.json` (confusion matrix, metrik, `missed_faults`), `quarantine_output.json`, `injected_dataset.json`, dan `execution_log.txt`.

![Metrik dan confusion matrix E1 dan E3](evidence/c01-03-metrics.jpeg)

## 2. Expected vs Actual Result

| Aspek | Expected (spesifikasi C01) | Actual (GRP-07, run_01) |
| :--- | :--- | :--- |
| **E1** recall | sekitar 0.55–0.68 | **0.5733** |
| **E1** fault tertangkap | sebagian fault sintaks/aritmetika | **TP = 43** (karantina 43 record) |
| **E1** fault lolos | fault semantik katalog/nama | **FN = 32** |
| **E1** false positive | — | **FP = 0** (precision 1.0, TNR 1.0) |
| **E3** karantina | 0 | **0** (valid = 500) |
| **E3** recall | 0.0 | **0.0** |
| **E3** FN | 75 | **75** (TP = 0, TN = 425) |

Confusion matrix:

| Skenario | TP | FP | TN | FN | Precision | Recall | Accuracy |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| SCN-E1-ACC | 43 | 0 | 425 | 32 | 1.0 | 0.5733 | 0.936 |
| SCN-E3-CONS | 0 | 0 | 425 | 75 | tidak terdefinisi (tidak ada prediksi positif) | 0.0 | 0.85 |

Rincian fault per tipe:

| Skenario | Tipe fault | Jumlah diinjeksi | Status |
| :--- | :--- | :---: | :--- |
| E1 | `E1_ARITHMETIC_TOTAL_MISMATCH` | 16 | tertangkap |
| E1 | `E1_OUT_OF_RANGE_QTY` | 17 | tertangkap |
| E1 | `E1_INVALID_ENUM` | 10 | tertangkap |
| E1 | `E1_SEMANTIC_UNKNOWN_ITEM` | 22 | **lolos (FN)** |
| E1 | `E1_SEMANTIC_PRICE_MISMATCH` | 10 | **lolos (FN)** |
| E3 | `E3_MENU_STALL_MISMATCH` | 19 | **lolos (FN)** |
| E3 | `E3_STALL_NAME_MISMATCH` | 17 | **lolos (FN)** |
| E3 | `E3_STUDENT_MAJOR_MISMATCH` | 20 | **lolos (FN)** |
| E3 | `E3_DUPLICATE_CONFLICT` | 19 | **lolos (FN)** |

Pada E1, jumlah tipe yang tertangkap (16 + 17 + 10 = 43) sama persis dengan jumlah karantina, dan jumlah tipe yang lolos (22 + 10 = 32) sama persis dengan FN. Pada E3, keempat tipe fault (19 + 17 + 20 + 19 = 75) seluruhnya lolos.

## 3. Penjelasan Singkat & Diagnosis / Trade-off

**Komponen yang bekerja.**
- `BatchValidator` memeriksa setiap record secara terpisah (satu baris pada satu waktu): tipe data, nilai enum, rentang kuantitas, dan aturan aritmetika `total_amount = quantity x unit_price`.
- Quarantine writer menulis record yang ditolak ke `quarantine_output.json` beserta `error_reasons`; record lolos ditulis ke `valid_output.json`.

**Mengapa sebagian fault E1 tertangkap.** Tipe `E1_ARITHMETIC_TOTAL_MISMATCH`, `E1_OUT_OF_RANGE_QTY`, dan `E1_INVALID_ENUM` melanggar aturan yang dapat dicek dari satu record saja (contoh karantina: total 20.500 padahal 1 x 8.000 = 8.000).

**Mengapa sebagian fault E1 lolos.** `E1_SEMANTIC_UNKNOWN_ITEM` dan `E1_SEMANTIC_PRICE_MISMATCH` menghasilkan record yang secara bentuk dan aritmetika valid (contoh lolos: item "Menu Khusus Tidak Terdaftar", 1 x 4.000 = 4.000). Kesalahannya baru terlihat bila record dibandingkan dengan katalog menu, dan validator tidak melakukan pencocokan itu. Alasan yang dicatat ground truth: `passed_existing_contract`.

**Mengapa seluruh fault E3 lolos (FN = 75).** Fault E3 adalah konflik antar-data: kecocokan menu dan stan, nama stan, jurusan mahasiswa, dan duplikasi `transaction_id`. Masing-masing record tetap valid bila diperiksa sendiri-sendiri. Mendeteksinya membutuhkan pengetahuan lintas-record atau data referensi (master data), yang tidak dimiliki validator berbasis baris tunggal. Karena itu quarantine = 0 dan recall = 0.0.

**Catatan interpretasi.** Accuracy E3 terlihat tinggi (0.85) hanya karena 425 dari 500 record memang bersih (TN). Recall 0.0 menunjukkan validator tidak mendeteksi satu pun fault E3. Precision dan F1 E3 tidak terdefinisi karena tidak ada prediksi positif.

**Dampak bila diteruskan ke Bronze/Silver/Gold.**
- **E1 yang lolos:** item di luar katalog dan harga yang tidak sesuai ikut masuk ke data tervalidasi, sehingga agregasi omzet per item atau kategori di lapisan Gold dapat menyimpang dari harga resmi.
- **E3 yang lolos:** duplikasi `transaction_id` dapat menggandakan transaksi pada penghitungan, dan ketidakcocokan stan, menu, atau jurusan dapat mengacaukan agregasi per stan atau per jurusan.
- Karena record bermasalah berstatus "valid", kesalahan tersebut tidak punya jejak di karantina dan sulit ditelusuri belakangan.

**Contoh payload.**

Dikarantina (E1, tipe aritmetika): `TXN-20261128-5XUMC`, `total_amount` 20500.0 padahal `quantity` 1 x `unit_price` 8000.0 = 8000.0. Pesan: *Value error, total_amount (20500.0) does not match quantity (1) * unit_price (8000.0) = 8000.0*.

![Contoh record yang dikarantina](evidence/c01-04-contoh-karantina.jpeg)

Lolos / false negative: `TXN-20261128-HH6OV` (E1, `E1_SEMANTIC_UNKNOWN_ITEM`, item "Menu Khusus Tidak Terdaftar") dan `TXN-20261128-JGP56` (E3, `E3_MENU_STALL_MISMATCH`).

![Contoh record yang lolos (E1 dan E3)](evidence/c01-05-contoh-lolos.jpeg)

## 4. Referensi Bukti & Checksum

- **Log / Artifact Path:**
  - `INDIVIDUAL-CHALLENGES/C01-FAULT-DIAGNOSIS/work/GRP-07/SCN-E1-ACC/run_01/execution_log.txt`
  - `INDIVIDUAL-CHALLENGES/C01-FAULT-DIAGNOSIS/work/GRP-07/SCN-E1-ACC/run_01/quarantine_output.json`
  - `INDIVIDUAL-CHALLENGES/C01-FAULT-DIAGNOSIS/work/GRP-07/SCN-E1-ACC/run_01/experiment_result.json`
  - `INDIVIDUAL-CHALLENGES/C01-FAULT-DIAGNOSIS/work/GRP-07/SCN-E3-CONS/run_01/experiment_result.json`
  - `INDIVIDUAL-CHALLENGES/C01-FAULT-DIAGNOSIS/evidence/` (screenshot)
- **Checksum / Hash:**
  - `canonical_records_sha256` Dataset B (tercatat di `execution_log.txt`): `0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4`
  - `generation_seed = 202607`; `fault_injection_seed` run E1 = `2788148904` (terpisah dari `generation_seed`)

![Isi execution_log.txt run E1](evidence/c01-06-execution-log.jpeg)
