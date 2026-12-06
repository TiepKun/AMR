# data/

Thư mục này **không commit dữ liệu** (xem `.gitignore`). Chỉ commit file README này.

| Thư mục | Nội dung | Tạo bởi |
|---|---|---|
| `raw/fasta/` | `<genome_id>.fna` tải từ BV-BRC | `src/s01_download_bvbrc.py` |
| `meta/` | bảng genome, `genome_feature` của tham chiếu, `sp_gene` | `src/s01_download_bvbrc.py` |
| `labels/` | nhãn AST (S/R). **Hiện chưa có cho MPN** | thủ công, xem `docs/00_quickstart_vi.md` |
| `interim/` | file trung gian lớn (ma trận k-mer...) | các script s0x |

Quy tắc: `genome_id` luôn đọc bằng `dtype=str`. `2104.14` và `2104.145` là hai genome khác nhau;
đọc bằng float sẽ hỏng ID.
