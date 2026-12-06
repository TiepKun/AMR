"""Phép kiểm cho s08_to_amrgnn.py: dữ liệu đã đúng định dạng repo của tác giả chưa.

Chạy phép kiểm này TRƯỚC khi gọi train.py. Các assert trong mã tác giả báo lỗi rất khó đọc.
"""
import pytest

pytestmark = pytest.mark.skip(reason="TODO: bỏ dòng này khi đã điền code vào src/")


def test_moi_id_deu_co_nhan():
    """Thiếu nhãn -> tác giả dừng ở assert 'Missing label value when merging'. TODO."""
    raise NotImplementedError


def test_hai_ma_tran_ke_cung_index_va_cot():
    """Khác nhau -> assert 'Different columns in adj_mat_1 and adj_mat_2'. TODO."""
    raise NotImplementedError


def test_moi_id_co_mot_file_pt():
    """Thiếu file .pt -> FileNotFoundError khi torch.load. TODO."""
    raise NotImplementedError


def test_file_ids_khong_co_header():
    """Mã tác giả đọc bằng header=None; có header thì dòng tiêu đề thành một id. TODO."""
    raise NotImplementedError
