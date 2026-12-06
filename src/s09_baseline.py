"""Bước 9 (mô hình). Baseline không dùng đồ thị, để biết đồ thị có đáng giá không.

Mục đích: có mốc so sánh trên CÙNG split trước khi kết luận về AMR-GNN.
Đầu vào: unitig_presence.npz (hoặc ma trận SNP), nhãn AST, splits
Đầu ra:  runs/<ngày>_baseline/{predictions.csv, metrics.json, run_manifest.json}
Phép kiểm đạt:
    - fit mọi bước tiền xử lý và chọn đặc trưng CHỈ trên tập train
    - chọn siêu tham số và ngưỡng trên validation, không bao giờ trên test
    - số dòng predictions.csv = số mẫu test; ID duy nhất

Các baseline nên có:
    - majority (đoán lớp đa số) - để biết sàn
    - logistic regression L2 trên unitig
    - XGBoost (giống bài B: max_depth=6, n_estimators=500)
    - elastic net của pyseer nếu muốn khớp cách chọn đặc trưng của bài A

Thí nghiệm đối chứng đáng làm (cả hai bài đều không nói rõ):
    (i)  chọn đặc trưng trên TOÀN BỘ dữ liệu rồi mới CV  <- như mô tả trong bài
    (ii) chọn đặc trưng TRONG từng fold train
    Báo chênh lệch (i) - (ii). Nếu chênh lớn thì số của bài là lạc quan.
"""


def fit_predict(X_train, y_train, X_test, model_name: str, seed: int = 42):
    """TODO."""
    raise NotImplementedError


def main() -> None:
    """TODO."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
