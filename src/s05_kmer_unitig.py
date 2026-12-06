"""Bước 5 (đặc trưng). k-mer canonical và unitig từ đồ thị de Bruijn nén.

Mục đích: ma trận có/không của unitig, là node feature của AMR-GNN và đặc trưng chính của bài B.
Đầu vào: data/raw/fasta/*.fna, conf/mpn.yaml (k, min_freq, max_freq)
Đầu ra:
    runs/<ngày>_unitig/unitigs_k31.fasta
    runs/<ngày>_unitig/unitig_presence.npz      (X[n_genome, n_unitig] nhị phân, n_kmers mỗi unitig)
    runs/<ngày>_unitig/feature_dictionary.tsv   (unitig, length, n_kmers, n_genomes, keep_5_95pct)
Phép kiểm đạt:
    - tổng n_kmers của mọi unitig == số k-mer canonical khác nhau trong hợp các genome
    - với mỗi genome: tổng n_kmers của các unitig có mặt đầy đủ == số k-mer khác nhau của genome đó
    - X chỉ chứa 0 và 1
    - số unitig giữ lại sau lọc tần suất > 0 (với n nhỏ, "5-95 %" của 41 genome là 3-38 genome)

HAI CÁCH, chọn một:
  (a) tự viết bằng numpy: mã hoá 2 bit, canonical = min(xuôi, bù ngược), nén đường không phân nhánh.
      ĐÃ CHẠY 07/12/2026 trên 41 genome MPN: 863.028 k-mer -> 9.055 unitig, ~11 s.
  (b) unitig-caller (bài A) hoặc DBGWAS (bài B). Bắt buộc nếu muốn so số với bài báo.

Lưu ý khi dùng unitig-caller để khớp với AMR-GNN: repo của tác giả chạy
`unitig-caller --simple --refs <strain_list> --unitigs <unitig_list>`, tức là
TRUY VẤN một danh sách unitig đã chọn sẵn, không phải gọi unitig từ đầu.
Danh sách đó đến từ elastic net của pyseer trên cohort gốc. Với MPN bạn phải tự
tạo danh sách này (xem s09_baseline.py) hoặc dùng toàn bộ unitig.
"""


def canonical_kmers(seq: str, k: int, circular: bool = True):
    """Mã k-mer canonical của một genome. TODO."""
    raise NotImplementedError


def build_unitigs(kmer_sets: list, k: int):
    """Nén đồ thị de Bruijn thành unitig. Trả (chuỗi unitig, n_kmers, ma trận X). TODO.

    Gợi ý: node có hướng (xuôi và bù ngược), nối x -> y khi x có đúng 1 cạnh ra
    và y có đúng 1 cạnh vào. Bậc vào của y = bậc ra của bù ngược của y.
    """
    raise NotImplementedError


def main() -> None:
    """TODO."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
