# WORKLOG

Ghi ngắn theo ID nhiệm vụ; chỉ ghi mốc có ý nghĩa, không chép log/code dài.

<!-- Mẫu (xóa khi dùng):
## T01
- Thay đổi: <file> — <gì>
- Kiểm tra: `<lệnh>` → <kết quả>
- Lỗi: ...
- Đã thử: (1) giả thuyết → kết quả; (2) ...
- Còn lại: ...
-->

## T00
- Thay đổi: TODO.md, thư mục runs/20261207_0243_A0_smoke/.
## T01 (haiku-helper)
- Thay đổi: RUN/00–03 (*.txt); external/amr-gnn (clone, checkout b6b599c); data/raw/data.tar.gz + data/raw/data/.
- Kiểm tra (phiên chính tự chạy lại): `git rev-parse HEAD` = b6b599cf…; `shasum -a 256 data/raw/data.tar.gz` = e24da967…2eb0 (khớp).
- Máy: Apple M4, arm64, 16 GiB, 87 GiB trống; python3 3.14.5 lỗi pyexpat; không có uv; conda 25.7.0. gdown 6.5.2 cài trong conda env 3.12 ở scratchpad.
- Còn lại: mâu thuẫn phiên bản ghim → giao T02.

## T02 (opus-architect)
- Kết quả: plan lưu tại RUN/plan_T02.md. Không sửa file. Đã resume 1 lần vì phiên bị ngắt trước khi agent trả plan.
- Phát hiện từ đọc mã (chưa xác minh): train.py logger=False; default_root_dir=/mnt/experiments; test_ids mặc định không tồn tại; rủi ro ID float (N3).

## T03 (sonnet-high)
- Thay đổi: .tools/ (uv 0.9.16), .venvs/amrgnn-b6b599c (uv sync --locked, E1, không dự phòng); scripts/run_a0.sh, scripts/check_run.py; tests/test_check_run.py; RUN/04_env.txt, 05_split_counts.*, check_splits.py, run_smoke.py, try_01, try_02.
- Kiểm tra: check_splits.py PASS (S/R khớp kỳ vọng, lệch 0); try_02 exit 0, 12/12 PASS; make test 6 passed, 11 skipped.
- Lỗi: try_01 FAIL do phép kiểm của wrapper (index ma trận kề float64 so với cột chuỗi), không phải dữ liệu/env; sửa phép kiểm, chạy lại try_02. try_01 giữ làm bằng chứng (NOTE.txt).
- Phiên bản thật: python 3.11.7, torch 2.9.1, lightning 2.2.0, torch-geometric 2.4.0, numpy 1.26.4; CPU; REPO sạch.
## T04 (phiên chính)
- Đã tự mở: try_02/RESULT.txt, metrics_epoch.jsonl (3 dòng, hữu hạn), ckpt (epoch=2-step=3.ckpt), command.txt, 05_split_counts.txt, 04_env.txt; chạy lại check_run.py → PASS; make test → 6 passed, 11 skipped; external/amr-gnn HEAD b6b599c, 0 file thay đổi.
- N3 đóng: không có float-coercion ID trên dữ liệu này.
- Mở: N1 (class_weight trên toàn bộ node gồm val/test?), N2 (BCELoss(weight) vs pos_weight?) — chưa xác minh, chưa kết luận. AUROC 0,995 và Se/Sp 0,934/0,992 là số tác giả báo cáo, chưa chạy.

## Notebook 04 — kết quả Colab (người dùng chạy) + kiểm cục bộ
- Colab: torch 2.14.1+cpu, Python 3.13; 25/25 ô code chạy không lỗi; SHA khớp; 200 epoch 84 s; best_epoch 40; AUROC 0,9959, Se 270/271, Sp 233/251 (VME 1/271, ME 18/251) ở ngưỡng 0,5.
- Cục bộ (torch 2.9.1, cùng seed 222): AUROC 0,9959, Se 269/271, Sp 233/251, best_epoch 40 → khớp Colab trừ 1 mẫu Se.
- Đồ thị: FCGR clique 171 node; SNP 166+2+2; 2.437/2.438 node cô lập; clique có S=63 R=108; predict trong clique 37 (16 S, 21 R), ngoài clique 485 (FP 2, FN 2).
- Cả 37 node predict trong clique cùng p = 0,6367 (1 giá trị duy nhất). Bỏ cạnh: AUROC 0,9983, Sp 237/251 (1 seed).
- Scripts phân tích: scratchpad (không lưu trong repo).
