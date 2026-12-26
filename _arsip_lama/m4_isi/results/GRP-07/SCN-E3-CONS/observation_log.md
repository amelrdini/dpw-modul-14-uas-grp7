# Log observasi E3 — GRP-07 / M4

## 1. Identitas run

Dataset DS-GRP-07, skenario SCN-E3-CONS, repetisi R05. Eksekusi 13 Desember 2026 pukul 14:47:49 UTC. Fault rate 15%, seed injeksi 3454668543.

## 2. Kondisi awal

Preflight PASS. Mode Validation-Boundary. Pemeriksaan Docker tidak dijalankan oleh preflight untuk mode ini. SHA-256 canonical Dataset B: 0d4707acb6522411aa500023454341acb570dbc6a456eae4ce12121f7b5f0ab4. Runner mencatat DatasetImmutable=True.

## 3. Hasil pengamatan

| Ukuran | Nilai |
| --- | ---: |
| Record masuk / valid / quarantine | 500 / 500 / 0 |
| Quarantine rate | 0% |
| TP / FP / TN / FN | 0 / 0 / 425 / 75 |
| Recall / specificity / FPR | 0% / 100% / 0% |
| Precision / F1 | N/A / N/A |
| Classifier accuracy | 85% |
| Durasi pemrosesan yang dilaporkan | 0,005883 detik |

Status COMPLETED, branch VALID, pipeline SUCCESS. evaluation_valid dan conservation_valid bernilai true.

## 4. Anomali

Ground truth mencatat 17 konflik jurusan mahasiswa, 24 konflik menu dan stan, 17 konflik nama stan, dan 17 konflik duplikasi. Seluruh 75 record yang terpengaruh lolos dari quarantine. Runner selesai tanpa error.

## 5. Diagnosis

Pada run ini, aturan di batas Validation tidak menangkap konflik relasional dan duplikasi yang disuntikkan. Classifier accuracy 85% berasal dari 425 true negative, sementara recall 0% menunjukkan validator melewatkan semua fault E3 pada run ini.

## 6. Bukti

- preflight: ../../../../UAS-DATA-QUALITY/01-ENVIRONMENT/preflight_GRP-07.json
- Run: run_05/run_manifest.json, run_05/ground_truth_manifest.json, run_05/experiment_result.json
- Output: run_05/valid_output.json dan run_05/quarantine_output.json
- Log: run_05/execution_log.txt
- Ringkasan: ../experiment_summary.csv
