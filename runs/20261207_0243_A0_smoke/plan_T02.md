# Plan T02 (opus-architect, tóm tắt)
ROOT=thư mục gốc dự án; REPO=external/amr-gnn; VENV=$ROOT/.venvs/amrgnn-b6b599c
## Môi trường (ưu tiên)
- E1: conda create -p .tools/uv-env python=3.12; pip install uv==0.9.16; `cd REPO && UV_PROJECT_ENVIRONMENT=$VENV uv sync --locked --no-dev` (uv.lock có wheel torch 2.9.1 macOS arm64, py3.11.7). Không relock. Gọi thẳng $VENV/bin/python.
- E1b: uv không tải được Python → conda create -p .tools/py3117 python=3.11.7; uv sync --locked --python <đó>.
- E2: uv hỏng → conda py3.11.7 + pip đúng bản lock (torch==2.9.1 lightning==2.2.0 torch-geometric==2.4.0 numpy==1.26.4 pandas==2.2.0 scikit-learn==1.4.0 scipy==1.16.3 torchmetrics==1.8.2 lightning-utilities==0.15.2 einops==0.7.0 hydra-core==1.3.2 omegaconf==2.3.0).
- E3: chỉ khi lỗi nội bộ torch/lightning/PyG hoặc UnpicklingError weights_only: torch==2.2.0 numpy==1.26.4 lightning==2.2.0.post0 torchmetrics==1.2.1 lightning-utilities==0.10.1 torch-geometric==2.4.0 pandas==2.2.0 scipy==1.12.0 scikit-learn==1.4.0 einops==0.7.0 hydra-core==1.3.2 omegaconf==2.3.0; assert numpy==1.26.4. Ghi rõ đã đổi phiên bản.
- Lỗi dữ liệu (Missing label, Different columns/index, sai số đếm) → không đổi env, báo BLOCKED.
- Kiểm env: import torch, torch_geometric, lightning, numpy, GCNConv(4,2), platform.machine()==arm64; REPO git status sạch trước/sau.
## Chạy 3 epoch
cwd=ROOT, đường dẫn tương đối (ROOT có dấu cách). Wrapper RUN/run_smoke.py (monkeypatch, không sửa mã tác giả): thêm REPO/src vào sys.path; bọc utils.create_graph_dataset ghi try_NN/dataset_stats.json (n_nodes, x.shape, số cạnh, S/R theo mask, thứ tự isolate_codes vs cột ma trận kề, class_weight); subclass lightning.Trainer thêm callback ghi metrics_epoch.jsonl (epoch,train_loss,train_auroc,val_loss,val_auroc,lr; bỏ sanity) và fit_end.json; runpy src/train.py. Thiếu train_loss → NaN + FAIL.
Overrides: data.input_dir=data/raw/data/extracted_unitigs data.antimicrobial=vancomycin data.labels=data/raw/data/ast_labels.csv data.whole_ids/train_ids/val_ids/predict_ids=data/raw/data/*.ids adj_matrix.file_path_1=.../fcgr_adj_matrix.csv file_path_2=.../snps_adj_matrix.csv trainer.model_checkpoint.dirpath=$T/ckpt trainer.default_root_dir=$T/lightning_root trainer.max_epochs=3 trainer.accelerator=cpu trainer.devices=1 trainer.seed=222 hydra.run.dir=$T/hydra hydra.job.chdir=false. Không override test_ids (mặc định không tồn tại → chỉ fit). T=RUN/try_NN, tee stdout.log, ghi exit_code.txt.
Cần vá mã tác giả → dừng, báo; nếu được duyệt: git diff > RUN/patches/NN_*.patch rồi checkout lại, ghi "A0 có vá".
## RUN thêm
04_env.txt, 05_split_counts.json/.txt (check_splits.py), run_smoke.py, check_splits.py, try_NN/{command.txt, versions.txt (pip freeze, mps.is_available), hydra/.hydra/*, stdout.log, exit_code.txt, dataset_stats.json, metrics_epoch.jsonl, fit_end.json, ckpt/*.ckpt, warnings.txt}, RESULT.txt.
## Phép kiểm
Trước train (check_splits.py, dtype=str): whole⊂labels; nhãn {0,1} không rỗng; 3 tập không giao, hợp = whole 2608; S/R train 804/864, val 201/217, predict 251/271; so cách đọc của tác giả (read_csv không dtype → astype(str)) với dtype=str: số ID khác nhau kỳ vọng 0 (RỦI RO float-coercion ID dạng x.1230→x.123, mask bỏ qua im lặng); cột 2 ma trận kề giống hệt; đối xứng; chéo 0; đếm cạnh; 2608 .pt cùng độ dài, chỉ {0,1}.
Sau train: exit 0; 3 dòng epoch 0,1,2 với train/val loss, auroc hữu hạn, loss>0; current_epoch=3; đúng 1 .ckpt đọc được; mask tổng 1668/418/522 và S/R khớp; isolate_codes trùng thứ tự cột; warnings.txt không có label/missing/index/mask/NaN; REPO git status sạch.
## Rủi ro
Lightning 2.2/PyG 2.4 trên torch 2.9.1 chưa kiểm trên macOS (dự phòng E3); float-coercion ID; monkeypatch Trainer (ghi chú vào RESULT); seed không bit-exact; .tools/.venvs vài GB.
