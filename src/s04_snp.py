"""Bước 4 (đặc trưng). Gọi SNP và indel so với genome tham chiếu.

Mục đích: ma trận kiểu gen theo vị trí, và refmap để chiếu toạ độ reference sang genome khác.
Đầu vào: data/raw/fasta/*.fna, conf/mpn.yaml (reference_id, anchor_k, max_gap)
Đầu ra:
    runs/<ngày>_snp/variants_vs_ref_long.csv   (genome_id, pos, ref, alt, type)
    runs/<ngày>_snp/snp_genotype_matrix.npz    (G[n_genome, n_site]: 1=alt, 0=ref, -1=không gióng được)
    runs/<ngày>_snp/snps_flagged.csv           (thêm cờ dense, private)
    runs/<ngày>_snp/macrolide_23S.csv          (base tại 4 vị trí macrolide của từng genome)
Phép kiểm đạt:
    - reference có A/A/A/C tại các vị trí 23S 2063/2064/2067/2617 (đánh số MPN)
    - phần reference được phủ >= 95 % cho mọi genome giữ lại
    - số SNP mỗi genome: MPN cùng loài thường vài trăm; > 2000 thì nghi gióng sai
    - pos là 1-based trên genome reference

HAI CÁCH GỌI SNP, chọn một và ghi rõ trong báo cáo:
  (a) tự viết: neo bằng k-mer duy nhất + chuỗi tăng dài nhất + Bio.Align.PairwiseAligner.
      Chạy được bằng numpy thuần, không cần cài gì thêm. ĐÂY LÀ BẢN ĐÃ CHẠY 07/12/2026.
  (b) công cụ chuẩn: minimap2 + bcftools, hoặc snippy (bài A dùng snippy v4.4.5).
      Bắt buộc dùng (b) khi viết kết quả cho người khác đọc. Dùng (a) để hiểu nguyên lý.
  Việc đối chiếu (a) với (b) trên cùng 41 genome là một thí nghiệm nhỏ và đáng làm.

ĐÁNH SỐ VỊ TRÍ 23S - đọc kỹ chỗ này:
    A2063G, A2064G, A2067G, C2617 trong tài liệu MPN dùng ĐÁNH SỐ CỦA MPN,
    tức chỉ số tính từ base đầu của gene 23S. Trong đánh số E. coli chúng là 2058, 2059, 2062, 2611.
    Nếu tra nhầm sang số E. coli sẽ ra base khác và kết luận sai.
    Trên M129 (NC_000912), 23S bắt đầu ở 120057, nên vị trí MPN 2063 = toạ độ genome 122119.
"""


def unique_anchors(seq: str, k: int):
    """Trả về (mã k-mer duy nhất, vị trí) của những k-mer chỉ xuất hiện 1 lần. TODO."""
    raise NotImplementedError


def call_variants(ref_seq: str, query_seq: str, anchor_k: int = 25, max_gap: int = 3000) -> dict:
    """Gọi SNP/indel. Trả dict có 'var', 'cov', 'refmap'. TODO.

    Cần xử lý: chọn chiều xuôi/ngược, và genome là vòng nên điểm bắt đầu của mỗi
    bản lắp có thể lệch nhau -> phải xoay query về cùng gốc với reference.
    """
    raise NotImplementedError


def flag_dense(variants, window: int = 20, min_count: int = 3):
    """Đánh dấu SNP nằm trong cụm dày (có thể là tái tổ hợp hoặc gióng sai). TODO."""
    raise NotImplementedError


def main() -> None:
    """TODO."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
