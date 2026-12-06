"""Phép kiểm cho s05 và s06. Chạy: pytest -q

Mục đích: bắt lỗi ngay khi bạn điền code, không phải sau khi đã chạy cả pipeline.
"""
import pytest

pytestmark = pytest.mark.skip(reason="TODO: bỏ dòng này khi đã điền code vào src/")


def test_canonical_kmer_doi_xung():
    """k-mer canonical của một chuỗi và của bù ngược phải giống nhau. TODO."""
    raise NotImplementedError


def test_so_kmer_cua_genome_vong():
    """Genome vòng dài L có đúng L k-mer (không phải L-k+1). TODO."""
    raise NotImplementedError


def test_fcgr_tong_bang_1():
    """Ảnh FCGR chuẩn hoá có tổng = 1 và kích thước 2^k x 2^k. TODO."""
    raise NotImplementedError


def test_unitig_bao_phu_het_kmer():
    """Tổng n_kmers của mọi unitig == số k-mer khác nhau trong hợp các genome. TODO."""
    raise NotImplementedError
