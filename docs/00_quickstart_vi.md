# Bắt đầu từ đâu

Repo này có hai nhánh việc độc lập. Làm nhánh 1 trước.

## Nhánh 1 — chạy mã của bài báo trên dữ liệu của chính bài báo

Mục đích: biết chắc mình chạy đúng, trước khi mang sang MPN.
Hướng dẫn đầy đủ: `docs/01_chay_bai_A_tren_du_lieu_tac_gia.md`.
Những gì đọc được từ mã tác giả: `docs/02_ghi_chu_doc_ma_amrgnn.md`.

## Nhánh 2 — tự tạo đặc trưng từ genome MPN

Thứ tự: `s01` → `s02` → `s04` (SNP, vì nó sinh ra refmap) → `s03` (gene, cần refmap)
→ `s05` (k-mer, unitig) → `s06` (FCGR) → `s07` (đồ thị) → `s11` (split) → `s09` → `s10`.

`s08_to_amrgnn.py` là cầu nối: xuất đặc trưng MPN sang đúng định dạng repo của tác giả.

Mỗi script đã có sẵn phần mô tả mục đích, đầu vào, đầu ra và **phép kiểm đạt** trong docstring.
Điền code rồi chạy phép kiểm; đừng chạy sang bước sau khi phép kiểm chưa đạt.

## Nhãn AST — việc còn thiếu

Kiểm ngày 07/12/2026: **BV-BRC không có bản ghi `genome_amr` nào cho MPN**, nên hiện không có y.
Ba lối đi, xếp theo mức độ nên làm:

| Lối | Việc phải làm | Đánh giá |
|---|---|---|
| Tìm MIC trong bài công bố gốc | Các bộ genome Hàn Quốc và Trung Quốc trong tập 41 genome thường kèm bảng MIC erythromycin. Tra theo assembly accession trong `data/meta/genomes.csv`. | Đúng hướng nhất. Đây là việc tiếp theo. |
| Dùng A2063G làm nhãn thay thế | 20/41 genome mang A2063G. | Chỉ để kiểm pipeline chạy thông. Mô hình sẽ học lại chính cái SNP đó, nên AUROC cao **không có nghĩa gì**. Phải ghi rõ đây là kiểu gen, không phải AST. |
| Đổi sang loài khác | Dùng *E. faecium*, *S. aureus*... nơi BV-BRC có AST | Mất chủ đề MPN |

Trong mọi báo cáo, phân biệt rõ ba thứ: **AST** (đo trong phòng thí nghiệm),
**kiểu gen** (có A2063G hay không), và **dự đoán của mô hình**. Ba cái này không thay thế nhau.

## Quy ước của repo

- Mọi `genome_id` là **chuỗi**. `2104.14` và `2104.145` là hai genome khác nhau.
- Mỗi lần chạy một thư mục riêng trong `runs/`, kèm `run_manifest.json`
  (lệnh, phiên bản, seed, commit, thời gian).
- Nhãn mức độ khi báo cáo: **smoke test** / **tái lập một phần** / **tái lập đầy đủ**.
  Chỉ ghi "đã chạy" khi có file kết quả hoặc log đọc được.
- Khoá tập test (`s11_splits.py`) trước khi chọn đặc trưng. Tiền xử lý, chọn đặc trưng và
  trọng số lớp chỉ fit trên train; siêu tham số và ngưỡng chọn trên validation.
