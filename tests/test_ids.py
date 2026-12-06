"""Phép kiểm về ID. Đây là lỗi hay gặp nhất và khó thấy nhất.

Bối cảnh: genome_id của BV-BRC có dạng '2104.145'. Đọc bằng float sẽ thành 2104.145
rồi in ra '2104.14' hoặc '2104.1450000001'. Và '2104.14' là một genome KHÁC.
"""
import pytest

pytestmark = pytest.mark.skip(reason="TODO: bỏ dòng này khi đã điền code vào src/")


def test_doc_id_la_chuoi():
    """Mọi hàm đọc bảng phải trả genome_id kiểu str. TODO."""
    raise NotImplementedError


def test_khong_mat_id_khi_ghep_nhan():
    """Ghép đặc trưng với nhãn không được làm mất dòng nào. TODO."""
    raise NotImplementedError


def test_id_khong_la_tien_to_cua_id_khac():
    """Cảnh báo nếu một id là tiền tố của id khác.

    Lý do: preprocess/convert_unitig_to_node_features.py của repo amr-gnn so khớp bằng
    `if isolate_id in line`, tức so khớp chuỗi con. Với '2104.14' và '2104.145' trong
    cùng một tập, kết quả sẽ sai mà không báo lỗi. TODO.
    """
    raise NotImplementedError
