# Ghi chú khi đọc mã AMR-GNN

Đọc ngày 07/12/2026, repo `github.com/andyvng/amr-gnn`, commit `b6b599c` (= HEAD lúc đọc,
và = commit ghi trong `provenance.json`). Mọi mục dưới đây là **đọc mã**, chưa phải chạy.

## 1. Mã trả lời được mấy câu còn treo trong phiếu đọc

| Câu hỏi treo | Câu trả lời từ mã | Vị trí |
|---|---|---|
| Lịch huấn luyện của GNN có giống đoạn mô tả CNN không? | Có. Adam `lr=1e-3`, `MultiStepLR(milestones=[50,100], gamma=0.1)`, tức 1e-3 → 1e-4 ở epoch 50 → 1e-5 ở epoch 100. `max_epochs: 200`. | `src/models.py` `configure_optimizers`; `conf/config.yaml` |
| Ngưỡng phân loại chọn trên tập nào, theo quy tắc nào? | **Không có quy tắc nào trong mã đã phát hành.** Ngưỡng cố định 0,5. Quy tắc max-F1 và argmin(2·VME + ME) nêu trong Methods không xuất hiện. | `src/models.py` `_generate_results` |
| k = 2 phần nghìn nằm ở đâu? | `data.retaining_pmille: 2` trong config huấn luyện. Nhưng `preprocess/config.yaml` lại đặt `keep_proportion: 0.01` (= 10 phần nghìn), và commit ngay trước đó tên là "Set the edge retaining threshold at 10 per mille". | `conf/config.yaml`, `preprocess/config.yaml` |
| Cạnh được giữ đúng bằng chỉ tiêu? | Không. Mã tăng dần ngưỡng khoảng cách rồi dừng ở ngưỡng **đầu tiên** mà số cạnh ≥ chỉ tiêu. Nhiều cặp cùng khoảng cách nên số cạnh thực tế thường lớn hơn. | `src/utils.py`, `preprocess/utils.py` |
| Thiết lập transductive? | Đúng. `trainer.fit(model, train_dataloaders=loader, val_dataloaders=loader)` — cùng một đồ thị, phân biệt bằng `train_mask` / `val_mask`. | `src/train.py`, `src/models.py` `forward` |

## 2. Hai chỗ cần tự kiểm trước khi tin số

**2.1 Trọng số lớp tính trên toàn bộ nhãn.**

```python
class_weight = dataset.y.eq(0).sum(dim=0) / dataset.y.eq(1).sum(dim=0)
```

`dataset.y` phủ mọi node trong `whole.ids`, gồm cả node validation và test. Đây là rò rỉ nhãn.
Mức độ nhỏ (chỉ một số vô hướng) nhưng có thật. Cách kiểm: tính lại chỉ trên `train_mask`
và xem kết quả có đổi không.

**2.2 Trọng số lớp có thể không làm việc như tên gọi của nó.**

```python
self.loss_fn = nn.BCELoss(class_weight)
```

Tham số vị trí đầu tiên của `nn.BCELoss` là `weight`, tức trọng số **theo từng phần tử**,
không phải `pos_weight`. Truyền vào một số vô hướng thì mọi phần tử bị nhân cùng một hằng số,
nghĩa là co giãn toàn bộ loss chứ không nâng trọng số lớp thiểu số.
Muốn cân bằng lớp phải dùng `BCEWithLogitsLoss(pos_weight=...)`.

Cách tự kiểm trong 5 phút: chạy hai lần với `data.use_class_weight=true` và `=false`,
so AUROC. Nếu khác nhau chỉ do tốc độ hội tụ chứ không do cân bằng lớp thì giả thuyết trên đúng.
Đây là nhận xét khi đọc mã, **chưa chạy để xác nhận**.

## 3. Ba cái bẫy khi chạy

**3.1 `preprocess/Snakefile` có đầu ra không khớp.** `rule all` và
`rule convert_unitig_to_node_features` khai báo đầu ra là `{sample}.csv`, nhưng
`convert_unitig_to_node_features.py` ghi ra `{sample}.pt`. Snakemake sẽ báo thiếu file đầu ra.
Sửa: đổi đuôi trong Snakefile thành `.pt`.

**3.2 So khớp ID bằng chuỗi con.** Trong `convert_unitig_to_node_features.py`:

```python
if isolate_id in line:
```

Với MPN điều này nguy hiểm thật sự: `2104.14` là chuỗi con của `2104.145`.
Nếu hai genome đó cùng có trong tập thì node feature bị gán sai mà không có lỗi nào.
Sửa: tách trường rồi so bằng `==`.

**3.3 `pivot` trên vị trí SNP có thể hỏng.** `compute_snp_distance_matrix.py` gọi
`snp_df.pivot(index="isolate_id", columns="POS", values="ALT")`.
Nếu một isolate có hai biến thể ở cùng một POS (đa allele, hoặc indel trùng chỗ với SNP)
thì pandas báo `Index contains duplicate entries`. Script cũng loại biến thể đồng nghĩa
(`synonymous_variant`) trước khi tính khoảng cách — chi tiết này không có trong bài.

## 4. Phiên bản: lockfile mới hơn bài báo

| Thành phần | Bài / môi trường conda | `uv.lock` của repo |
|---|---|---|
| torch | 2.2.0 | **2.9.1** |
| torch-geometric | 2.4.0 | 2.4.0 |
| lightning | 2.1.3 / 2.2.0 | 2.2.0 |
| scikit-learn | 1.4.0 | 1.4.0 |
| Python | 3.11.7 | ≥ 3.11.7 |

PyG 2.4.0 ra đời trước torch 2.9 khá xa. Đây là chỗ dễ vỡ nhất khi cài.
Nếu `import torch_geometric` lỗi thì ghim torch về 2.2.x cho khớp bài, và ghi vào log lần chạy.

Tin tốt cho máy Mac: `preprocess/amrgnn.yaml` có dòng `prefix: /opt/anaconda3/envs/amrgnn`
và gói `libcxx`, tức là môi trường tiền xử lý này được export **từ một máy macOS**.
Nó chứa `snippy=4.6.0`, `unitig-caller=1.3.0`, `minimap2=2.28`.
Chưa rõ là osx-64 (chạy qua Rosetta) hay osx-arm64 — cần tự kiểm bằng
`conda search -c bioconda snippy --platform osx-arm64`.
Lưu ý bài báo ghi snippy v4.4.5 và unitig-caller v1.2.1, còn môi trường này là 4.6.0 và 1.3.0.

## 5. Định dạng dữ liệu mà `src/train.py` cần

```
data/
├── ast_labels.csv          cột 'id' + cột tên thuốc (0 = S, 1 = R)
├── whole.ids               mỗi dòng một id, KHÔNG header
├── train.ids, val.ids, predict.ids
├── extracted_unitigs/<id>.pt    tensor 1 chiều, độ dài = số unitig
├── snps_adj_matrix.csv     ma trận KỀ nhị phân, index_col=0
└── fcgr_adj_matrix.csv
```

Ba điều dễ sai:
1. Thứ tự node lấy theo **cột của ma trận kề thứ nhất**, không theo `whole.ids`.
2. Hai ma trận kề phải có index và cột giống hệt nhau, cùng thứ tự (có `assert`).
3. `ast_labels.csv` phải phủ mọi id trong `whole.ids`, nếu không dừng ở
   `assert "Missing label value when merging"`.

Với `adj_matrix.use_precompute_matrix: True` (mặc định) mã nhận thẳng **ma trận kề**.
Muốn đưa vào **ma trận khoảng cách** thì đặt `False`, khi đó mã tự cắt ngưỡng theo
`data.retaining_pmille`.
