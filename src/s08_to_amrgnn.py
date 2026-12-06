"""Bước 8 (cầu nối). Xuất đặc trưng MPN sang đúng định dạng repo amr-gnn cần.

Mục đích: để chạy src/train.py của tác giả trên dữ liệu của mình mà không sửa mã của họ.
Đầu vào: unitig_presence.npz, snps_adj_matrix.csv, fcgr_adj_matrix.csv, nhãn AST
Đầu ra (đặt vào external/amr-gnn/data_mpn/):
    ast_labels.csv          cột 'id' (chuỗi) + một cột tên thuốc, giá trị 0 = S, 1 = R
    whole.ids               mọi id, mỗi dòng một id, KHÔNG header
    train.ids / val.ids / predict.ids
    extracted_unitigs/<id>.pt   tensor 1 chiều float, độ dài = số unitig, giá trị 0/1
    snps_adj_matrix.csv / fcgr_adj_matrix.csv   (index_col=0 là id)
Phép kiểm đạt (chạy trước khi gọi train.py, nếu không sẽ gặp lỗi khó đọc):
    - mọi id trong whole.ids đều có một dòng trong ast_labels.csv  -> nếu thiếu, utils.py
      của tác giả dừng ở assert "Missing label value when merging"
    - index và cột của hai ma trận kề giống hệt nhau, cùng thứ tự -> assert "Different columns"
    - mỗi id trong whole.ids có đúng một file extracted_unitigs/<id>.pt
    - mọi tensor .pt cùng độ dài
    - train/val/predict không giao nhau

ĐÃ ĐỌC MÃ TÁC GIẢ (commit b6b599c, 07/12/2026) - những điểm bắt buộc phải khớp:
    - ast_labels.csv phải có cột tên đúng là 'id'; mã đọc  pd.read_csv(labels)['id'].astype(str)
    - các file .ids đọc bằng header=None, nên KHÔNG được có dòng tiêu đề
    - node feature đọc bằng torch.load(f"{isolate}.pt"), một file cho mỗi isolate
    - thứ tự node lấy theo CỘT của ma trận kề thứ nhất, không phải theo whole.ids
    - hai ma trận kề trong demo đã là ma trận KỀ nhị phân (adj_matrix.use_precompute_matrix=True),
      không phải ma trận khoảng cách. Nếu bạn đưa vào khoảng cách thì phải đặt
      use_precompute_matrix=False và để mã tự cắt ngưỡng theo data.retaining_pmille.
"""


def write_node_features(X, genome_ids, outdir) -> None:
    """Ghi mỗi genome thành một tensor .pt. TODO."""
    raise NotImplementedError


def write_id_files(train, val, predict, whole, outdir) -> None:
    """Ghi các file .ids, không header. TODO."""
    raise NotImplementedError


def check_amrgnn_inputs(data_dir) -> dict:
    """Chạy toàn bộ phép kiểm ở trên, trả dict kết quả. TODO."""
    raise NotImplementedError


def main() -> None:
    """TODO."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
