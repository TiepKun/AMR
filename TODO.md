# TODO

## Mục tiêu và phạm vi hiện tại
A0 smoke test AMR-GNN (andyvng/amr-gnn @ b6b599c), E. faecium–vancomycin, 3 epoch, CPU. Không phải tái lập. Không viết thân hàm src/s01…s11; không dùng dữ liệu MPN; không sửa external/amr-gnn (nếu buộc vá → .patch trong RUN); không chạy 200 epoch (A1) khi chưa có xác nhận.
RUN = `runs/20261207_0243_A0_smoke`

## Trạng thái
[TODO] [DOING] [VERIFY] [BLOCKED] [DONE]

## Nhiệm vụ
- [x] [DONE] T00 — Lập TODO/RUN. Bằng chứng: TODO.md, runs/20261207_0243_A0_smoke/
- [x] [DONE] T01 — haiku-helper: (a) máy → RUN/00_machine.txt; (b) clone+checkout b6b599c → RUN/01_repo.txt; (c) tải dữ liệu, SHA-256 khớp → RUN/02_data_sha.txt; (d) tra cứu file:line. Bằng chứng: RUN/00_machine.txt (Apple M4, arm64, 16 GiB), 01_repo.txt (HEAD=b6b599c), 02_data_sha.txt (MATCH), 03_lookup.txt; phiên chính đã đọc lại và chạy lại shasum.
- [x] [DONE] T02 — opus-architect: plan môi trường/chạy 3 epoch/cấu trúc RUN. Bằng chứng: RUN/plan_T02.md (tóm tắt plan agent trả về).
- [x] [DONE] T03 — sonnet-high: dựng env, scripts/run_a0.sh, đếm S/R, scripts/check_run.py + test, make test. Bằng chứng: RUN/try_02/RESULT.txt (TONG: PASS), RUN/05_split_counts.txt, RUN/04_env.txt, scripts/run_a0.sh, scripts/check_run.py, tests/test_check_run.py; `make test` = 6 passed, 11 skipped.
- [x] [DONE] T04 — Phiên chính tự kiểm bằng chứng T01–T03, ghi WORKLOG. Bằng chứng: phiên chính đã mở RUN/try_02/*, 05_split_counts.txt, chạy lại check_run.py (PASS), make test, kiểm git external/amr-gnn (HEAD b6b599c, 0 thay đổi).

## Việc tiếp theo (chưa xác minh, không kết luận)
- [ ] [TODO] N1 — Nghi vấn: class_weight tính trên toàn bộ node gồm val/test.
- [ ] [TODO] N2 — Nghi vấn: BCELoss(class_weight) nhận `weight`, không phải `pos_weight`.
- Ghi chú: AUROC 0,995 và Se/Sp 0,934/0,992 là số "tác giả báo cáo", không phải kết quả đã chạy.

## Tiếp tục từ đây
- Công việc hiện tại: không (A0 xong)
- Bước tiếp theo: chờ bạn quyết định: N1/N2 (đọc mã class_weight/BCELoss), A1 200 epoch (cần xác nhận), commit (cần xác nhận)
- File liên quan: docs/01_chay_bai_A_tren_du_lieu_tac_gia.md, docs/02_ghi_chu_doc_ma_amrgnn.md, external/README.md
- Blocker: (không)

## Quyết định quan trọng cần giữ
- Chạy tuần tự T01→T04; CPU; split cố định của tác giả.
- Dữ liệu giải nén ở data/raw/data/ (archive có thư mục gốc data/), không phải data/raw/.
- Máy: python3 hệ thống 3.14.5 lỗi pyexpat; không có uv; có conda 25.7.0. Chưa có .gitignore (external/ chưa bị ignore).
- Mâu thuẫn phiên bản ghim (chưa kết luận): torch 2.9.1 (uv.lock) / 2.2.0 (envs) / 2.2.2 (preprocess); pytorch-lightning 2.6.0 vs 2.1.3; Python 3.11.7 vs 3.12.3.
- Quyết định T02: dùng uv --locked (torch 2.9.1) qua conda-installed uv; dự phòng E1b/E2/E3 theo plan. Rủi ro cần kiểm: ID bị ép float trong utils.py (mask im lặng bỏ ID) → N3.
- [x] [DONE] N3 — Nghi vấn: utils.py đọc .ids/labels bằng pd.read_csv không dtype (ID dạng x.1230 → x.123); Kết quả: check_splits.py → 0 ID khác nhau giữa cách đọc của tác giả và dtype=str ở whole/train/val/predict/labels (RUN/05_split_counts.txt); lỗi không tái hiện trên dữ liệu này.
- A0 PASS chỉ là smoke test (3 epoch). train_auroc ~0.5 ở 3 epoch không có ý nghĩa đánh giá. Không có số nào ở đây để so với bài báo.
- Chưa commit: scripts/, tests/test_check_run.py, runs/20261207_0243_A0_smoke/ (có ckpt, nên kiểm kích thước), .gitignore, TODO/WORKLOG. .vscode/ chưa rõ nguồn.

## Phát hiện từ notebook 04 (Colab 200 epoch + kiểm cục bộ, 07/12/2026)
- [ ] [TODO] N4 — Đồ thị của gói dữ liệu gần như vô dụng cho 93,5% node: FCGR = 1 clique đúng 171 node (14.535 = C(171,2)); SNP = 1 thành phần 166 node + 2 cặp; 2.437/2.438 node cô lập. Cần xác minh nguyên nhân (nghi: quy tắc ngưỡng + hòa khoảng cách) — chưa kết luận.
- [ ] [TODO] N5 — Cả 37 node predict nằm trong clique nhận CÙNG một xác suất (0,6367) → 21 R đúng, 16 S sai (16/18 FP của mô hình). Bỏ cạnh (1 seed): AUROC 0,9983, Sp 237/251, tốt hơn có cạnh (0,9959; 233/251). Cần lặp nhiều seed trước khi kết luận.
- N2 thêm bằng chứng yếu: ablation local 3 epoch, class_weight bật/tắt cho AUROC 0,9153 vs 0,9154 (class_weight là số vô hướng 0,929).
