# Phương án C: chạy AMR-GNN trên chính cohort của tác giả

Mục tiêu của bước này **không phải** ra số mới. Mục tiêu là biết chắc bạn chạy đúng mã của
tác giả, trước khi mang pipeline sang MPN. Nếu bỏ qua bước này, lúc kết quả MPN xấu bạn sẽ
không phân biệt được "dữ liệu MPN khó" với "mình chạy sai".

Bộ dữ liệu dùng: *E. faecium* – vancomycin (2.608 isolate), là bộ mẫu tác giả phát hành kèm repo.
Dự án đã có mốc baseline trên chính bộ này (`verified_results/`), nên có thứ để so.

Nhãn khi báo cáo: **A0 = smoke test**, **A1 = tái lập một phần**. Không gọi là tái lập đầy đủ,
vì đặc trưng (862 unitig) do tác giả chọn sẵn trên một split chưa biết.

---

## Bước 0. Xác minh máy (làm trước, một lần)

```bash
mkdir -p runs/$(date +%F)_env && {
uname -m; sw_vers -productVersion
sysctl -n machdep.cpu.brand_string
sysctl -n hw.memsize | awk '{printf "RAM %.1f GiB\n",$1/2^30}'
df -h . | tail -1
python3 -c "import sys,platform;print(sys.version.split()[0],platform.machine())"
} | tee runs/$(date +%F)_env/env.txt
```

**Phép kiểm đạt:** `uname -m` in `arm64`; brand string chứa `Apple M4`; Python in `arm64`.
Nếu Python in `x86_64` thì bạn đang chạy qua Rosetta — vẫn chạy được nhưng phải ghi vào log,
vì tốc độ và phiên bản gói sẽ khác.

Chỉ sau bước này mới được viết "đã chạy trên Mac M4" vào `AMR_State.md`.

---

## Bước 1. Lấy mã đúng commit

```bash
cd external
git clone https://github.com/andyvng/amr-gnn.git
cd amr-gnn
git checkout b6b599cfcd97b0cf1cd4af3c74ac40ad5c858164
git log --oneline -1          # phải in: b6b599c Remove non-essential files
```

**Phép kiểm đạt:** dòng log in đúng `b6b599c`. Ghi commit này vào manifest lần chạy.

---

## Bước 2. Cài môi trường

Có hai đường. Chọn một và ghi vào log bạn chọn đường nào.

### 2a. Docker (giống tác giả nhất, nên dùng khi muốn so số)

```bash
docker build -f Dockerfile -t amrgnn:latest .
```

Image gốc là `python:3.11.7-slim-bookworm`. Trên Apple Silicon, Docker Desktop sẽ lấy biến thể
arm64 nếu có; nếu không thì chạy emulation và **chậm hơn nhiều** — kiểm bằng
`docker run --rm amrgnn:latest -c "import platform;print(platform.machine())"`.

### 2b. uv (chạy thẳng trên máy, nhanh hơn, dễ gỡ lỗi hơn)

```bash
# cài uv: https://docs.astral.sh/uv/getting-started/installation/
uv sync --locked
uv run python -c "import torch, torch_geometric; print(torch.__version__, torch_geometric.__version__)"
```

**Phép kiểm đạt:** lệnh trên in ra hai số phiên bản mà không lỗi.

**Chỗ dễ vỡ nhất:** `uv.lock` của repo giải ra **torch 2.9.1**, trong khi bài báo dùng torch 2.2.0
và `torch-geometric` bị ghim ở 2.4.0 (ra đời trước torch 2.9 khá xa).
Nếu `import torch_geometric` lỗi, ghim torch về 2.2.x cho khớp bài rồi thử lại, và **ghi vào log**
rằng bạn đã đổi phiên bản — đây đúng là loại chênh lệch làm số không khớp.

MPS (GPU của Mac): **chưa thử ở bước này**. Chạy CPU cho đạt đã, rồi mới thử
`trainer.accelerator=mps`, và khi thử phải kiểm cả chiều lan truyền ngược, không chỉ forward.

---

## Bước 3. Tải bộ dữ liệu mẫu và kiểm toàn vẹn

```bash
uv tool install gdown      # hoặc: pip install gdown
gdown 1KZlLvAF8jPyPk2YkW-LNbqb0gFUmu7rS
shasum -a 256 data.tar.gz
tar -xzvf data.tar.gz && rm data.tar.gz
```

**Phép kiểm đạt:** SHA-256 bằng
`e24da96716af03f9c13830b09da0c99e1aed43332300b356c65216a53ef32eb0`
(giá trị này lấy từ `provenance.json` của dự án, đã xác minh 15/11/2026).
Nếu khác thì **dừng lại**: hoặc file đã đổi, hoặc tải thiếu. Đừng chạy tiếp rồi mới thắc mắc.

Sau khi giải nén phải có:

```
data/ast_labels.csv  whole.ids  train.ids  val.ids  predict.ids
     extracted_unitigs/  fcgr_adj_matrix.csv  snps_adj_matrix.csv
```

---

## Bước 4. Kiểm dữ liệu TRƯỚC khi huấn luyện

Đây là bước hay bị bỏ qua nhất và cũng là bước có giá trị học nhất.
Dùng `notebooks/02_audit_amrgnn_demo.ipynb` trong repo của bạn.

| Kiểm cái gì | Phép kiểm đạt |
|---|---|
| Số mẫu mỗi tập | train 804 S + 864 R; val 201 S + 217 R; predict 251 S + 271 R (mốc dự án, 15/11/2026) |
| Giao nhau giữa các tập | bằng 0 |
| ID đọc dạng chuỗi | `dtype=str`, không có ID nào bị biến thành số |
| `whole.ids` ⊂ `ast_labels.csv` | đúng; `ast_labels.csv` có 2.872 dòng, dư 264 dòng ngoài danh sách |
| Giá trị node feature | mọi tensor `.pt` chỉ chứa 0 và 1, cùng độ dài (862) |
| Hai ma trận kề | đối xứng, đường chéo 0, index và cột **giống hệt nhau cùng thứ tự** |
| Số cạnh | đếm phần tử khác 0 ngoài đường chéo rồi chia 2 |

Về số cạnh: với n = 2.608 thì có 3.399.528 cặp. Nếu dựng ở 2‰ sẽ ra khoảng 6.799 cạnh,
nếu ở 10‰ thì khoảng 33.995. Hai ma trận trong gói dữ liệu đã là **ma trận kề dựng sẵn**,
nên con số thực tế cho bạn biết tác giả đã dùng ngưỡng nào — repo có cả hai giá trị ở hai
file config khác nhau (xem `docs/02`). Ghi lại con số đếm được dù nó khớp hay không khớp.

Một con số nữa đáng ghi: tỷ lệ cạnh có ít nhất một đầu mút nằm trong tập predict.
Đồ thị dựng trên toàn bộ isolate và mô hình là transductive, nên node test **có tham gia**
lan truyền thông tin. Đây không phải lỗi, nhưng nó quyết định cách bạn diễn giải kết quả,
và nó có nghĩa là pipeline này không dùng thẳng được cho một chủng mới đến sau.

---

## Bước 5. A0 — smoke test, 3 epoch, CPU

```bash
uv run src/train.py \
  data.input_dir=data/extracted_unitigs \
  data.antimicrobial=vancomycin \
  data.labels=data/ast_labels.csv \
  data.whole_ids=data/whole.ids \
  data.train_ids=data/train.ids \
  data.val_ids=data/val.ids \
  adj_matrix.file_path_1=data/fcgr_adj_matrix.csv \
  adj_matrix.file_path_2=data/snps_adj_matrix.csv \
  trainer.model_checkpoint.dirpath=../../runs/$(date +%F)_amrgnn_smoke/ckpt \
  trainer.max_epochs=3 \
  trainer.accelerator=cpu
```

**Phép kiểm đạt:** loss hữu hạn ở cả 3 epoch; có file `.ckpt` sinh ra; không có cảnh báo
về thiếu nhãn hay lệch index. Chưa quan tâm đến điểm số.

Lưu vào `runs/<ngày>_amrgnn_smoke/`: lệnh đầy đủ, `uv pip freeze` (hoặc `pip freeze`),
commit, seed, `trainer.accelerator`, và log stdout.

---

## Bước 6. A1 — 200 epoch rồi dự đoán

Chạy lại lệnh trên với `trainer.max_epochs=200`, bỏ `trainer.accelerator=cpu` nếu muốn thử MPS,
đổi thư mục checkpoint sang `runs/<ngày>_amrgnn_a1/ckpt`. Rồi:

```bash
uv run src/predict.py \
  data.input_dir=data/extracted_unitigs \
  data.antimicrobial=vancomycin \
  data.labels=data/ast_labels.csv \
  data.whole_ids=data/whole.ids \
  data.predict_ids=data/predict.ids \
  adj_matrix.file_path_1=data/fcgr_adj_matrix.csv \
  adj_matrix.file_path_2=data/snps_adj_matrix.csv \
  trainer.model_checkpoint.dirpath=../../runs/$(date +%F)_amrgnn_a1/ckpt \
  prediction.outdir=../../runs/$(date +%F)_amrgnn_a1/results
```

**Phép kiểm đạt:** `prediction_results.csv` có đúng 522 dòng, ID duy nhất, và
confusion matrix cộng lại đúng 271 R + 251 S.

`src/predict.py` yêu cầu thư mục checkpoint chứa **đúng một** file `.ckpt`
(`assert len(checkpoint) == 1`). Nếu bạn chạy huấn luyện hai lần vào cùng thư mục thì sẽ hỏng —
mỗi lần chạy một thư mục riêng, đúng như quy ước `runs/` của dự án.

---

## Bước 7. Đánh giá, và so với mốc đã có

Dùng `src/s10_eval.py` của bạn, **không** dùng lại hàm của tác giả, để mọi mô hình trong dự án
cùng được chấm bằng một bộ code.

Cần báo: số S/R, confusion matrix, macro-F1, AUROC, AP, VME = FN/271, ME = FP/251,
mỗi tỷ lệ kèm tử số và mẫu số. Khoảng tin cậy bootstrap, ghi rõ lấy mẫu lại theo isolate.

Mốc để so (đều trên **cùng** 522 isolate test):

| Nguồn | AUROC | Se | Sp | VME | ME |
|---|---|---|---|---|---|
| Logistic của dự án (`verified_results/`, Linux CPU 15/11/2026) | 0,9980 | 266/271 = 0,9815 | 240/251 = 0,9562 | 5/271 = 1,85 % | 11/251 = 4,38 % |
| Bài báo, cặp *E. faecium*–vancomycin | 0,995 | 0,934 | 0,992 | — | — |
| AMR-GNN bạn vừa chạy | ? | ? | ? | ? | ? |

Đọc bảng này cho đúng:

- Số của bài là **trung bình 10 split ngẫu nhiên** với quy tắc ngưỡng riêng, không phải một
  split cố định như của bạn. Lệch là chuyện bình thường, không phải lỗi.
- Mã đã phát hành dùng **ngưỡng cố định 0,5**, không dùng quy tắc argmin(2·VME + ME) nêu trong bài.
  Muốn so Se/Sp với bài thì phải tự áp quy tắc ngưỡng lên cột xác suất.
- Baseline logistic đã đạt 0,998 trên cặp này. Nên đừng kỳ vọng GNN thắng rõ rệt ở đây;
  cặp *E. faecium*–vancomycin là bài toán dễ (vanA/vanB là gene mắc phải, tín hiệu rất mạnh).
  Giá trị của bước này là **xác nhận bạn chạy đúng**, không phải xếp hạng mô hình.

**Phép kiểm đạt của cả phương án C:** AUROC của AMR-GNN trên split này nằm trong khoảng
hợp lý quanh 0,99. Nếu ra 0,5–0,7 thì gần như chắc chắn là lỗi ghép ID hoặc lỗi thứ tự node,
quay lại bước 4.

---

## Bước 8. Ba thí nghiệm nhỏ nên làm luôn khi môi trường còn nóng

Mỗi cái một thư mục `runs/` riêng, mỗi cái chỉ đổi một thứ.

1. **Bỏ cạnh.** `data.no_edge=true`. Cho biết phần đóng góp của đồ thị so với chỉ dùng node feature.
2. **Trọng số lớp.** Chạy `data.use_class_weight=true` và `=false`. Xem `docs/02` mục 2 —
   có lý do để nghi ngờ tham số này không làm việc như tên gọi.
3. **Một đồ thị thay vì hai.** Truyền cùng một ma trận vào cả `file_path_1` và `file_path_2`.
   Đây là ablation rẻ nhất cho câu hỏi "hợp nhất hai biểu diễn có đáng không".

Ba thí nghiệm này dùng lại đúng split của tác giả nên so sánh được với nhau, và chúng trả lời
đúng câu hỏi mà đề tài của bạn đang hỏi.

---

## Sau phương án C thì đi đâu

Khi A0 và A1 đạt, bạn đã có pipeline chạy được và một bộ phép kiểm biết dùng.
Lúc đó mới quay lại MPN, và việc còn thiếu duy nhất là **nhãn AST** —
BV-BRC không có bản ghi `genome_amr` nào cho MPN. Xem `docs/00_quickstart_vi.md` mục "Nhãn".
