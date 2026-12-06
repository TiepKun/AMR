"""Hàm dùng chung: đọc cấu hình, đọc FASTA, ghi log lần chạy.

Mục đích: mọi script s0x dùng chung một chỗ đọc config và ghi manifest,
để mỗi lần chạy đều có đủ lệnh, phiên bản thư viện, seed và thời gian.

Phép kiểm đạt: `load_config()` trả về dict có khoá 'dataset', 'paths', 'kmer';
`write_manifest()` tạo file JSON đọc được bằng `json.load`.
"""

from pathlib import Path


def load_config(path: str = "conf/mpn.yaml") -> dict:
    """Đọc conf/mpn.yaml. TODO."""
    raise NotImplementedError


def read_fasta(path) -> str:
    """Đọc một FASTA, nối mọi record thành một chuỗi hoa. TODO.

    Lưu ý: genome hoàn chỉnh của MPN chỉ có 1 record; bản lắp draft có nhiều contig.
    Nếu có nhiều contig thì KHÔNG nối thẳng (sẽ tạo k-mer giả ở chỗ nối) -> trả về list.
    """
    raise NotImplementedError


def genome_ids(fasta_dir) -> list[str]:
    """Danh sách genome_id = tên file bỏ đuôi. Luôn là str. TODO."""
    raise NotImplementedError


def new_run_dir(out_dir: str, tag: str) -> Path:
    """Tạo runs/<ngày>_<tag>/ mới, không ghi đè. TODO."""
    raise NotImplementedError


def write_manifest(run_dir, cfg: dict, extra: dict | None = None) -> None:
    """Ghi run_manifest.json: lệnh, phiên bản python/numpy/pandas, seed, cfg, thời gian. TODO."""
    raise NotImplementedError
