# Observasi Full-Stack E4 R01 ? GRP-07 / M4

## Identitas dan kondisi awal

- Dataset DS-GRP-07, skenario SCN-E4-TIME, R01, mode Full-Stack.
- Rentang UTC 2026-12-14T14:39:09Z sampai 2026-12-14T14:42:17Z. Run Airflow \`fs_GRP-07_SCN-E4-TIME_r01_20261214T143909\`.
- Dataset B SHA-256 kanonik \`0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4\`. Matrix SHA-256 \`cf06ec774f41582a7cc9f186455bd1dd7b91741fc2bcf469f2a59f803a0f0f69\`.
- Seed dataset 202607, seed injeksi 2610499318, referensi 2026-11-28T20:00:00Z, SLA 86400 detik. Preflight M4 tersedia di \`01-ENVIRONMENT/preflight_GRP-07.json\`.

## Hasil aktual

| Ukuran | Hasil |
| --- | --- |
| Branch / pipeline / Airflow | VALID / SUCCESS / success |
| Durasi Airflow | 186.933 detik |
| Masuk / valid / karantina | 500 / 500 / 0 |
| TP / FP / TN / FN | 0 / 0 / 425 / 75 |
| Precision / recall / F1 | N/A / 0% / N/A |
| TNR / FPR / classifier accuracy | 100% / 0% / 85% |
| Rekonsiliasi dataset | 500/500 ID, completeness 100%, 0 omisi |
| Timeliness berbasis simulasi | 425 tepat waktu, 23 timestamp masa depan, 52 pelanggaran lag simulasi |
| Staging eksperimen / fakta Gold / agregat Gold | 473 / 473 / 15 |
| dbt | 7 model sukses, 57 tes lulus, 0 gagal |
| Status evaluasi / konservasi | true / true |

## Anomali dan diagnosis

Ground truth mencatat 24 keterlambatan kedatangan, 23 timestamp masa depan, dan 28 ketidaksesuaian tanggal transaksi. Seluruh 75 fault lolos validator baseline. Precision dan F1 tetap N/A karena validator tidak menandai record sebagai positif. Classifier accuracy 85% adalah ukuran klasifikasi deteksi fault.

Silver mengecualikan 27 transaksi berstatus pembayaran FAILED. Rekonsiliasi berdasarkan ID mengonfirmasi bahwa 69 dari 75 fault E4 mencapai Gold. Rinciannya 24 keterlambatan, 20 timestamp masa depan, dan 25 ketidaksesuaian tanggal. Kelulusan 57 uji dbt menilai aturan struktural proyek dan tidak mengukur cakupan deteksi SLA E4. Setelah full-refresh, katalog eksperimen mencatat 0 foreign key fisik di Gold.

## Bukti

- \`results_fullstack/GRP-07/SCN-E4-TIME/run_01/\` memuat ground truth, dataset injeksi, valid/quarantine output, log, manifest, dan hasil resmi.
- \`results_fullstack/GRP-07/fullstack_run_summary.csv\` memuat ringkasan Full-Stack terpisah.
- \`evidence/airflow-task-instances.json\`, \`evidence/minio-pipeline-metrics.json\`, dan \`evidence/minio-dbt-test.json\` merekam keberhasilan task dan publikasi metrik.
- \`evidence/warehouse-production-after.txt\` dan \`evidence/warehouse-production-verified.png\` membuktikan hasil warehouse produksi. Gold dan staging masing-masing berisi 238 baris dengan fingerprint historis cocok.
