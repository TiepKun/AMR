"""Bước 7 (đặc trưng). Ma trận kề kiểu AMR-GNN từ khoảng cách SNP và FCGR.

Mục đích: hai đồ thị cùng node, khác cạnh, để đưa vào hai nhánh GCN.
Đầu vào: snp_genotype_matrix.npz, fcgr_k7_wholegenome.npz, conf/mpn.yaml (retaining_pmille)
Đầu ra:
    runs/<ngày>_graph/snps_adj_matrix.csv   (nhị phân, có header và index là genome_id)
    runs/<ngày>_graph/fcgr_adj_matrix.csv
Phép kiểm đạt:
    - đối xứng, đường chéo = 0
    - index và cột của hai file GIỐNG HỆT nhau và cùng thứ tự (AMR-GNN assert điều này)
    - số cạnh ~ int(n(n-1)/2 * pmille/1000)

Cách của tác giả (src/utils.py và preprocess/utils.py trong repo amr-gnn):
    tăng dần ngưỡng khoảng cách, dừng ở ngưỡng ĐẦU TIÊN mà số cạnh >= chỉ tiêu.
    Vì nhiều cặp có cùng khoảng cách nên số cạnh thực tế thường LỚN HƠN chỉ tiêu.
    Khoảng cách SNP dùng metric 'hamming' của scipy (tỷ lệ vị trí khác nhau, không phải số đếm).
    Khoảng cách FCGR dùng euclid trên ảnh đã làm phẳng.

CẢNH BÁO về cỡ mẫu: k = 2 phần nghìn là tham số cho cohort hàng nghìn isolate.
Với n = 41 thì n(n-1)/2 = 820 cặp, 2 phần nghìn chỉ cho 1 cạnh - đồ thị gần như rỗng.
Phải tăng k (ví dụ 50-100) và GHI RÕ là đã đổi, hoặc gom thêm genome.

Decoupling (xoá cạnh giữa hai isolate cùng ST): cần bảng ST.
MPN không dùng MLST phổ biến; có thể thay bằng nhóm theo type P1 (type 1 / type 2) hoặc theo cụm SNP.
Nếu thay thì ghi rõ đã thay bằng gì, đừng gọi là "decoupling theo ST".
"""


def distance_to_adjacency(dist_df, keep_proportion: float):
    """Chuyển ma trận khoảng cách thành ma trận kề nhị phân. TODO."""
    raise NotImplementedError


def main() -> None:
    """TODO."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
