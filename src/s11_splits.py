"""Bước phụ (khoá tập test). Tạo split và KHOÁ lại trước mọi bước dùng nhãn.

Mục đích: tránh rò rỉ. Phải chạy TRƯỚC s09_baseline.py và trước khi chọn đặc trưng.
Đầu vào: nhãn AST, (tuỳ chọn) bảng nhóm dòng
Đầu ra:  data/labels/splits.tsv  (id, split in {train,val,test}, group)
Phép kiểm đạt:
    - ba tập không giao nhau; hợp của chúng = tập id có nhãn
    - không có nhóm (dòng) nào nằm ở cả train và test khi strategy == "group"
    - tỷ lệ R trong mỗi tập được ghi vào log

Vì sao phải chia theo nhóm với MPN: trong 41 genome đã tải có cặp chỉ cách nhau 2-3 SNP
(2104.164 vs 2104.166: 2 SNP). Chia ngẫu nhiên sẽ đặt hai chủng gần như giống hệt nhau
vào train và test, và điểm số sẽ đẹp một cách vô nghĩa.
Đây đúng là điều mà nhánh Hu trong dự án đang đo.
"""


def make_groups_from_snp_distance(dist_matrix, threshold: int = 20):
    """Gom genome thành nhóm bằng ngưỡng khoảng cách SNP. TODO."""
    raise NotImplementedError


def main() -> None:
    """TODO."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
