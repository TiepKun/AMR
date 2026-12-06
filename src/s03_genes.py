"""Bước 3 (đặc trưng). Gene kháng và gene độc lực.

Mục đích: ma trận có/không của gene, nhất quán giữa mọi genome.
Đầu vào: data/raw/fasta/*.fna, data/meta/ref_features.csv, data/meta/sp_gene.csv
Công cụ: pyrodigal (translation_table=4 cho Mycoplasma: TGA mã hoá Trp, không phải stop)
Đầu ra:
    runs/<ngày>_genes/pyrodigal_counts.csv       (genome_id, n_genes, n_partial, table)
    runs/<ngày>_genes/gene_presence_ref.npz      (P[n_genome, n_CDS], locus_tags, genome_ids)
    runs/<ngày>_genes/projected_presence.csv     (locus AMR/độc lực của reference chiếu lên mọi genome)
Phép kiểm đạt:
    - pyrodigal báo table == 4 cho mọi genome
    - trên reference: dịch mọi CDS bằng bảng 4 -> không có stop ở giữa, độ dài chia hết cho 3
    - số gene mỗi genome trong khoảng +-5 % so với reference

CẠM BẪY đã gặp (07/12/2026): ma trận sp_gene lấy trực tiếp từ BV-BRC cho từng genome KHÔNG
so sánh được giữa các genome, vì M129 được gắn nhãn theo tên gene (P1, P200) còn genome khác
theo tên sản phẩm. Cột sẽ lệch nhau do cách đặt tên chứ không do sinh học.
Cách làm đúng: lấy tập locus của reference rồi chiếu sang genome khác bằng toạ độ gióng
(độ phủ >= 90 % coi là có). Xem hàm project_reference_loci().

CẠM BẪY thứ hai: với MPN, hit "Antibiotic Resistance" của BV-BRC hầu hết là gene ĐÍCH
(gyrA, gyrB, rpoB, rpsL, tuf, fus...), không phải gene kháng mắc phải. Có hit != kháng.
"""


def call_genes(seq: str, table: int = 4) -> list:
    """Gọi gene bằng pyrodigal. TODO."""
    raise NotImplementedError


def project_reference_loci(ref_features, refmap_per_genome, min_cov: float = 0.9):
    """Chiếu locus của reference sang từng genome qua refmap từ s04_snp. TODO."""
    raise NotImplementedError


def main() -> None:
    """TODO."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
