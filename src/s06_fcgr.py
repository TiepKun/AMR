"""Bước 6 (đặc trưng). FCGR - Frequency Chaos Game Representation.

Mục đích: biến mỗi genome (hoặc mỗi gene) thành một ảnh 2^k x 2^k để CNN/khoảng cách dùng được.
Đầu vào: data/raw/fasta/*.fna (hoặc đoạn gene cắt theo refmap của s04), conf/mpn.yaml (fcgr.k)
Đầu ra:
    runs/<ngày>_fcgr/fcgr_k7_wholegenome.npz   (F[n_genome, 128, 128], đã chuẩn hoá tổng = 1)
    runs/<ngày>_fcgr/fcgr_k7_gene_channels.npz (F[n_genome, n_gene, 128, 128])
Phép kiểm đạt:
    - mỗi ảnh có tổng = 1 (sai số 1e-6)
    - k=7 -> đúng 128 x 128 = 16.384 ô
    - số ô khác 0 gần bằng số 7-mer khác nhau của genome

Quy ước góc (phải ghi rõ, vì mỗi bài dùng một kiểu và ảnh sẽ khác nhau):
    bản đã chạy 07/12/2026 dùng A=(0,0), C=(0,1), G=(1,1), T=(1,0);
    base ĐẦU của k-mer là bit thấp nhất, base CUỐI quyết định góc phần tư lớn nhất.
    Repo AMR-GNN dùng một hàm CGR khác (preprocess/compute_fcgr_distance_matrix.py).
    Hai quy ước cho ảnh khác nhau nhưng cùng lượng thông tin; CHỈ ĐƯỢC so sánh trong cùng quy ước.

AMR-GNN xếp 57 gene kháng thành 57 kênh. Với MPN, danh sách gene kháng thật rất ngắn
(kháng chủ yếu do đột biến điểm 23S, không do gene mắc phải), nên dùng gene ĐÍCH
(gyrA, gyrB, parC, parE, rplD, rplV, rpsL, rpoB, tuf, fus) + 23S + 16S làm kênh.
"""


def fcgr(seq: str, k: int = 7):
    """Đếm k-mer lên lưới chaos game, chuẩn hoá tổng = 1. TODO."""
    raise NotImplementedError


def main() -> None:
    """TODO."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
