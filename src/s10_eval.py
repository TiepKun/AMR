"""Bước 10 (đánh giá). Tính chỉ số theo đúng yêu cầu của dự án.

Mục đích: so sánh công bằng giữa baseline và AMR-GNN trên CÙNG cohort và CÙNG split.
Đầu vào: predictions.csv (id, y_true, y_proba, y_pred)
Đầu ra:  metrics.json, confusion_matrix.csv, evaluation.png
Phép kiểm đạt:
    - với mỗi tỷ lệ lỗi phải ghi tử số và mẫu số, không chỉ phần trăm
    - confusion matrix cộng lại đúng bằng số S và số R của tập test
    - nếu tập test thiếu một lớp thì đánh dấu chỉ số liên quan là "không xác định", không ghi 0

Chỉ số bắt buộc: số S/R, confusion matrix, macro-F1, AUROC, average precision (AP),
    VME = FN / (số R thật)   - rất lớn (very major error): gọi chủng kháng thành nhạy
    ME  = FP / (số S thật)   - lớn (major error): gọi chủng nhạy thành kháng
Khoảng tin cậy: bootstrap, GHI RÕ đơn vị lấy mẫu lại (isolate hay bệnh nhân hay dòng).
    Nếu nhiều isolate cùng một dòng thì bootstrap theo isolate cho CI hẹp hơn thực tế.

Về ngưỡng: mã của tác giả (src/models.py, hàm _generate_results) dùng NGƯỠNG CỐ ĐỊNH 0.5,
    không phải quy tắc argmin(2*VME + ME) hay max-F1 nêu trong phần Methods của bài.
    Nếu muốn so với số trong bài thì phải tự áp quy tắc ngưỡng lên cột y_proba.
"""


def compute_metrics(y_true, y_proba, threshold: float = 0.5) -> dict:
    """TODO."""
    raise NotImplementedError


def bootstrap_ci(y_true, y_proba, metric_fn, n: int = 1000, unit=None):
    """TODO."""
    raise NotImplementedError


def main() -> None:
    """TODO."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
