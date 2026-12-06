"""Bước 2 (kiểm tra chất lượng). QC các genome đã tải.

Mục đích: loại genome hỏng trước khi tính đặc trưng, và ghi lại lý do loại.
Đầu vào: data/raw/fasta/*.fna, data/meta/genomes.csv
Đầu ra:  runs/<ngày>_qc/qc_genomes.csv  (genome_id, n_records, length, non_ACGT, GC_pct, sha256)
         runs/<ngày>_qc/excluded.csv    (genome_id, lý do)
Phép kiểm đạt:
    - mọi genome giữ lại: non_ACGT == 0 (hoặc ghi rõ ngưỡng N cho phép)
    - GC_pct nằm trong 39-41 % (MPN); ngoài khoảng này thì nghi nhiễm, phải xem lại
    - length trong 0,78-0,83 Mb
    - không có sha256 trùng nhau (nếu trùng = tải hai lần cùng một genome)

TODO cân nhắc thêm: CheckM (completeness/contamination) như bài B, nhưng cần CSDL ~1,4 GB.
Nếu bỏ CheckM thì phải ghi trong báo cáo là "QC theo metadata BV-BRC", không nói là đã chạy CheckM.
"""


def qc_one(genome_id: str, seq: str) -> dict:
    """TODO."""
    raise NotImplementedError


def main() -> None:
    """TODO."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
