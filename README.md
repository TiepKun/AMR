# AMR

Dự đoán kiểu hình kháng kháng sinh từ hệ gen vi khuẩn, bắt đầu với
*Mycoplasma pneumoniae* (MPN) và dữ liệu BV-BRC.

Repo này gồm hai phần:

1. **Tự tạo đặc trưng từ genome FASTA** — gene kháng và độc lực, SNP, k-mer, unitig, FCGR —
   để hiểu từng biểu diễn thực sự là gì.
2. **Chạy lại hai bài báo** trên dữ liệu của chính họ trước, rồi mới trên MPN.

| Bài | Trích dẫn | Mã |
|---|---|---|
| A. AMR-GNN | Nguyen H-A và cs., *Nat Commun* 17:3555 (2026), DOI 10.1038/s41467-026-69934-8 | https://github.com/andyvng/amr-gnn |
| B. Unitig-centered pan-genome | Do DT và cs., *CSBJ* 23:1864–1876 (2024), DOI 10.1016/j.csbj.2024.04.035 | không có mã công khai |

## Cài đặt

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Phần AMR-GNN có môi trường riêng, xem `docs/01_chay_bai_A_tren_du_lieu_tac_gia.md`.

## Cấu trúc

```
conf/mpn.yaml      tham số của toàn bộ pipeline
data/              dữ liệu (không commit)
src/s01..s11       mỗi bước một file, chạy theo thứ tự số
external/          nơi clone repo của hai bài báo (không commit)
runs/              mỗi lần chạy một thư mục, có manifest
tests/             phép kiểm, chạy bằng pytest
docs/              hướng dẫn tiếng Việt
notebooks/         chỉ để nhìn và kiểm tra
```

Mỗi file trong `src/` hiện chỉ có docstring mô tả **mục đích, đầu vào, công cụ, đầu ra và
phép kiểm đạt**, cùng chữ ký hàm. Phần thân để trống cho bạn tự điền.

## Bắt đầu

Đọc `docs/00_quickstart_vi.md`.
