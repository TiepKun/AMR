"""Bước 1 (dữ liệu). Tải genome MPN và metadata từ BV-BRC.

Mục đích: có FASTA + annotation + bảng specialty gene để làm mọi bước sau.
Đầu vào: conf/mpn.yaml (taxon_id, reference_id, n_genomes).
Công cụ: BV-BRC REST API, https://www.bv-brc.org/api/
Đầu ra:
    data/raw/fasta/<genome_id>.fna
    data/meta/genomes.csv              (genome_id, genome_name, strain, assembly_accession,
                                        isolation_country, collection_year, genome_length, genome_status)
    data/meta/ref_features.csv         (genome_feature của reference: patric_id, refseq_locus_tag,
                                        feature_type, start, end, strand, gene, product)
    data/meta/sp_gene.csv              (sp_gene: property, source, gene, product, evidence, antibiotics)
Phép kiểm đạt:
    - mỗi .fna bắt đầu bằng '>'; tổng độ dài 0,78-0,83 Mb; không có ký tự ngoài ACGT
    - số dòng genomes.csv = số file .fna
    - ref_features.csv có >= 700 dòng feature_type == 'CDS'
    - genome_id đọc bằng dtype=str

Ghi chú API (đã thử 07/12/2026):
    - FASTA:   /genome_sequence/?eq(genome_id,<id>)&http_accept=application/dna+fasta
    - genome:  /genome/?eq(taxon_id,2104)&select(...)&limit(500)      (Accept: application/json)
    - feature: /genome_feature/?and(eq(genome_id,<id>),eq(annotation,PATRIC))&select(...)&limit(5000)
    - sp_gene: /sp_gene/?in(genome_id,(<id1>,<id2>,...))&select(...)&limit(20000)
    - FTP ftp.bvbrc.org bị reset từ môi trường cloud; dùng REST.
"""

import argparse


def fetch_json(url: str) -> list[dict]:
    """GET một endpoint BV-BRC, trả về list bản ghi. TODO."""
    raise NotImplementedError


def fetch_fasta(genome_id: str) -> str:
    """Tải FASTA của một genome. TODO."""
    raise NotImplementedError


def main() -> None:
    """TODO."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
