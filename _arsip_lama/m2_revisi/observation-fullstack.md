# Observasi Full-Stack E2 R01 — GRP-07 / M2

Uji coba pada laptop M4 menggunakan runner Linux sementara, Python 3.13.18, image Airflow yang sudah ada. Machine ID HOST-9094879203 berasal dari runner. Hasil bukan submission resmi Dhini.

Airflow DAG run: fs_GRP-07_SCN-E2-COMP_r01_20261213T160523. Status: success. Durasi Airflow: 8.889 detik.

480 record masuk, 425 lolos, 55 dikarantina (11,4583%). Dari dataset dasar 500 record, 20 record dihilangkan. TP/FP/TN/FN = 55/0/425/0. Recall 100% pada record yang masuk; completeness 96%.

Cabang INVALID / pipeline REJECTED sesuai ambang quarantine 10%. Airflow dan runner selesai sukses; task penolakan sukses dan webhook terkirim. Transformasi Spark dan dbt dilewati pada cabang penolakan. Evaluasi dan konservasi valid serta Dataset B identik.

Warehouse produksi tetap 238 baris fakta dan 238 baris staging dengan fingerprint identik. Database eksperimen tetap kosong. Semua 124 checksum M4 dan 9 checksum bukti Full-Stack yang gagal cocok. Ke-14 container bersama tetap sama sejak perbaikan Scheduler; container runner sementara sudah bersih.

Bukti: results_fullstack/GRP-07/SCN-E2-COMP/run_01, fullstack-terminal.txt, warehouse-after-attempt-02.txt, dan warehouse-after-attempt-02.png.
