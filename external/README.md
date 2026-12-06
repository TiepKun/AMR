# external/

Mã của người khác, **không commit vào repo này** (xem `.gitignore`).

## Bài A - AMR-GNN (có mã công khai)

```bash
cd external
git clone https://github.com/andyvng/amr-gnn.git
cd amr-gnn
git checkout b6b599cfcd97b0cf1cd4af3c74ac40ad5c858164
```

Commit `b6b599c` là bản đã ghi trong `provenance.json` của dự án và cũng là HEAD của nhánh
chính khi kiểm ngày 07/12/2026.

Cấu trúc thật của repo:

| Đường dẫn | Vai trò |
|---|---|
| `conf/config.yaml` | mọi siêu tham số (Hydra) |
| `src/train.py` | huấn luyện |
| `src/predict.py` | dự đoán, ghi `prediction_results.csv` |
| `src/explain.py` | Integrated Gradients |
| `src/models.py` | GCN 2 lớp x 128 + low-rank fusion |
| `src/utils.py` | dựng đồ thị, đọc nhãn, tạo mask |
| `preprocess/Snakefile` | từ bản lắp -> node feature + 2 ma trận kề |
| `envs/amr_gnn.yml` | môi trường huấn luyện (Linux, CUDA 11.8) |
| `preprocess/amrgnn.yaml` | môi trường tiền xử lý (snippy, unitig-caller, minimap2) |

## Bài B - Unitig-centered pan-genome (KHÔNG có mã công khai)

PDF không có mục Code availability. Phần này là **tái xây dựng từ mô tả**, không phải tái lập.
Công cụ bài dùng: DBGWAS (https://gitlab.com/leoisl/dbgwas), k=31, rồi XGBoost.
