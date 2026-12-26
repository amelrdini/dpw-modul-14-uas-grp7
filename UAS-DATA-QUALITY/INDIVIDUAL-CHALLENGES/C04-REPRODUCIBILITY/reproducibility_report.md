# CHALLENGE OBSERVATION & EXECUTION LOG (INDIVIDUAL) — C04 REPRODUCIBILITY

- **Student ID (NIM):** `3324600021`
- **Nama:** Amelia Rahmadini
- **Group ID:** `GRP-07` | **Member Slot:** `M1`
- **Challenge ID:** `C04`
- **Tanggal & Waktu Eksekusi (UTC):** `2026-12-10T05:02:32Z` (waktu penulisan manifest `run_seedA_1`)
- **Infrastruktur Lokal:** CampusFlow local copy (Docker Desktop, Python 3.12.10, Windows PowerShell)

## 1. Kondisi Awal & Perintah yang Dijalankan

Kondisi awal: `group_config.json` GRP-07 berisi `group_date = 2026-11-28` dan `generation_seed = 202607`. Dataset B resmi kelompok sudah dibangkitkan satu kali di `01-ENVIRONMENT/generated/GRP-07/`.

- SHA-256 `group_config.json` sebelum challenge: `d6c2fac72f9b7bdc92094c00266bdf614e2c6597fd59f724a2fc4c9fd6b9694e`
- `canonical_records_sha256` Dataset B resmi: `0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4`

![Kondisi awal: hash config dan Dataset B resmi](evidence/c04-01-baseline.jpeg)

```powershell
# Run 1 — seed A (202607)
powershell -ExecutionPolicy Bypass -File "UAS-DATA-QUALITY\scripts\uas-generate-data.ps1" -GroupConfigPath "UAS-DATA-QUALITY\config\group_config.json" -OutputDir "UAS-DATA-QUALITY\INDIVIDUAL-CHALLENGES\C04-REPRODUCIBILITY\run_seedA_1"

# Run 2 — seed A (202607), folder berbeda
powershell -ExecutionPolicy Bypass -File "UAS-DATA-QUALITY\scripts\uas-generate-data.ps1" -GroupConfigPath "UAS-DATA-QUALITY\config\group_config.json" -OutputDir "UAS-DATA-QUALITY\INDIVIDUAL-CHALLENGES\C04-REPRODUCIBILITY\run_seedA_2"

# Salinan config uji dengan seed B (= 202607 + 100 = 202707), lalu Run 3
python -c "import json; from pathlib import Path; cfg=json.loads(Path('UAS-DATA-QUALITY/config/group_config.json').read_text()); cfg['generation_seed']=int(cfg['generation_seed'])+100; Path('UAS-DATA-QUALITY/INDIVIDUAL-CHALLENGES/C04-REPRODUCIBILITY/seedB_config.json').write_text(json.dumps(cfg, indent=2))"
powershell -ExecutionPolicy Bypass -File "UAS-DATA-QUALITY\scripts\uas-generate-data.ps1" -GroupConfigPath "UAS-DATA-QUALITY\INDIVIDUAL-CHALLENGES\C04-REPRODUCIBILITY\seedB_config.json" -OutputDir "UAS-DATA-QUALITY\INDIVIDUAL-CHALLENGES\C04-REPRODUCIBILITY\run_seedB"
```

![Run seed A pertama](evidence/c04-02-run-seedA-1.jpeg)

![Run seed A kedua](evidence/c04-03-run-seedA-2.jpeg)

![Run seed B dan isi seedB_config.json](evidence/c04-04-run-seedB.jpeg)

## 2. Expected vs Actual Result

- **Expected:** `run_seedA_1` dan `run_seedA_2` memiliki `canonical_records_sha256` identik dengan Dataset B resmi. `run_seedB` memiliki hash berbeda, tetap 500 record valid, 0 quarantine. `group_config.json` utama tidak berubah.
- **Actual:**

| Run | Seed | Record valid | Canonical SHA-256 | Sama dengan resmi? |
| :--- | :---: | :---: | :--- | :---: |
| Dataset B resmi (`01-ENVIRONMENT`) | 202607 | 500 | `0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4` | — |
| `run_seedA_1` | 202607 | 500 (0 errors) | `0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4` | Ya |
| `run_seedA_2` | 202607 | 500 (0 errors) | `0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4` | Ya |
| `run_seedB` | 202707 | 500 (0 errors) | `481cc2d9535d96c560bf1aed3a157803836a991b079aa78fdc33fb0d10de38d2` | Tidak |

- SHA-256 `group_config.json` setelah challenge: `d6c2fac72f9b7bdc92094c00266bdf614e2c6597fd59f724a2fc4c9fd6b9694e` (sama dengan sebelum challenge, config utama tidak berubah).

![Perbandingan hash tiga run terhadap Dataset B resmi](evidence/c04-05-comparison.jpeg)

## 3. Penjelasan Singkat & Diagnosis / Trade-off

- **Determinisme.** Generator membangkitkan data dari `generation_seed`, `group_date`, dan jumlah record. Dengan input yang sama (seed 202607), dua run terpisah menghasilkan `canonical_records_sha256` yang sama persis dan sama dengan Dataset B resmi. Ini berarti Dataset B dapat direproduksi, termasuk di komputer anggota kelompok lain, selama `group_config.json` identik.
- **Sensitivitas terhadap seed.** Mengubah seed dari 202607 menjadi 202707 menghasilkan hash yang sama sekali berbeda (`481cc2d9...`), padahal tanggal dan jumlah record sama dan tetap 500 record valid tanpa quarantine. Perubahan sekecil apa pun pada seed menghasilkan dataset berbeda, dan itu dibuktikan lewat perbedaan hash.
- **`raw_file_sha256` vs `canonical_records_sha256`.** `raw_file_sha256` adalah hash dari byte file CSV apa adanya, sehingga berubah kalau format penulisan file berubah. `canonical_records_sha256` dihitung dari isi record yang valid, sehingga yang dibandingkan adalah isi datanya. Hash canonical dipakai untuk membuktikan keseragaman dataset antar anggota kelompok.
- **`generation_seed` vs `fault_injection_seed`.** `generation_seed` hanya dipakai satu kali untuk membangkitkan Dataset B dan harus tetap sama untuk seluruh kelompok. `fault_injection_seed` adalah seed terpisah yang berbeda untuk setiap kombinasi grup, skenario, dan nomor run pada eksperimen E0–E4. Keduanya dipisahkan agar variasi antar repetisi eksperimen berasal dari injeksi kesalahan, bukan dari perubahan dataset dasar.
- **Konsekuensi.** Jika keempat anggota tidak memiliki hash canonical yang sama, hasil run mereka tidak dapat digabungkan secara valid pada tahap konsolidasi kelompok.

## 4. Referensi Bukti & Checksum

- **Log / Artifact Path:**
  - `INDIVIDUAL-CHALLENGES/C04-REPRODUCIBILITY/run_seedA_1/` (CSV + manifest)
  - `INDIVIDUAL-CHALLENGES/C04-REPRODUCIBILITY/run_seedA_2/` (CSV + manifest)
  - `INDIVIDUAL-CHALLENGES/C04-REPRODUCIBILITY/run_seedB/` (CSV + manifest)
  - `INDIVIDUAL-CHALLENGES/C04-REPRODUCIBILITY/seedB_config.json`
  - `INDIVIDUAL-CHALLENGES/C04-REPRODUCIBILITY/evidence/` (screenshot)
- **Checksum / Hash:**
  - Seed A (202607): `0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4`
  - Seed B (202707): `481cc2d9535d96c560bf1aed3a157803836a991b079aa78fdc33fb0d10de38d2`
  - `group_config.json`: `d6c2fac72f9b7bdc92094c00266bdf614e2c6597fd59f724a2fc4c9fd6b9694e`
