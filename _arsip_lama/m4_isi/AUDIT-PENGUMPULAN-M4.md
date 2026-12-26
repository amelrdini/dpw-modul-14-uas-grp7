# Audit paket M4 ? GRP-07

Paket kontribusi untuk konsolidasi Amel. Alokasi M4 berisi enam run Validation-Boundary (E3 R05 dan E4 R01?R05) plus satu Full-Stack resmi E4 R01. Enam run lama digunakan kembali. Keluaran Full-Stack berasal dari attempt-04 dan memiliki status COMPLETED, evaluation_valid=true, conservation_valid=true, serta execution_id unik.

- \`config/group_config.json\` adalah konfigurasi kelompok dari koordinator. Dataset B resmi dan manifest tersedia di \`01-ENVIRONMENT/generated/GRP-07/\`; preflight M4 tersedia di \`01-ENVIRONMENT/\`.
- Tiga checksum terkunci dan 13 checksum artefak Full-Stack resmi cocok. SHA-256 Dataset B cocok sebelum dan sesudah run.
- \`results/\` dan \`results_fullstack/\` mengikuti direktori masukan merger. Log observasi Validation E3/E4 dan Full-Stack E4 tersedia. Ringkasan Full-Stack terpisah dari statistik Validation.
- Warehouse produksi tetap 238 baris Gold dan 238 staging. Kedua fingerprint cocok dengan baseline historis. Screenshot terminal berasal dari kueri produksi aktual.
- Paket hanya berisi evidence kontribusi M4 yang terverifikasi. Konsolidasi 30 run, quality score kelompok, laporan akhir 08-REPORTING dan UAS_BUNDLE adalah keluaran tahap kelompok. Individual Challenges C01?C04 memiliki bundel terpisah sebagaimana ketentuan resmi.
- CRC ZIP, manifest internal SHA-256, checksum ZIP eksternal, daftar namafile, dan pengecualian file credential diperiksa saat pembuatan paket.
