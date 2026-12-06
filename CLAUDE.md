# AMR

## Model routing and usage

Phiên chính: Sonnet 5.5, effort medium (chọn trên giao diện; file này không đổi được model phiên chính).

- Phiên chính xử lý trực tiếp code thông thường: feature đã rõ yêu cầu, bug đã hiểu, test và refactor cục bộ. Việc rất nhỏ đã đủ ngữ cảnh cũng làm trực tiếp.
- `haiku-helper` (haiku-5-5, low): việc đơn giản, phạm vi rõ, dễ kiểm chứng. Gom các tra cứu liên quan vào một nhiệm vụ.
- `sonnet-high` (sonnet-5-5, high): debug hoặc logic cần suy luận sâu.
- `opus-architect` (opus-5-5, high): kiến trúc và plan thay đổi lớn. Opus chốt thiết kế; Sonnet tiếp tục triển khai.
- Chọn tuyến theo độ khó và ảnh hưởng, không chỉ theo số file. Chọn đúng tuyến ngay; không bắt buộc đi qua đủ Haiku, Sonnet, Opus.
- Khi gọi agent, giữ nguyên model và effort trong định nghĩa. Chỉ giao: mục tiêu, phạm vi file, ràng buộc, bằng chứng đã biết, điều đã thử, tiêu chí hoàn thành.
- Không phân tích lại phần việc đã có kết quả đủ tin cậy.
- Sau hai hướng xử lý không tiến triển, chuyển bằng chứng cho tuyến phù hợp (NEEDS_SONNET → sonnet-high, NEEDS_OPUS → opus-architect). Không gọi lại nhiệm vụ BLOCKED y nguyên khi chưa có dữ kiện mới.
- Chỉ chạy song song các nhiệm vụ độc lập; không để hai agent cùng sửa một phạm vi file.
- Chạy kiểm tra liên quan và kiểm tra bắt buộc của dự án (`make test` = `pytest -q`).
- Báo kết quả ngắn: thay đổi, kiểm tra đã chạy, vấn đề còn lại.

## Task workflow (TODO.md / WORKLOG.md)

TODO.md là tiến độ lưu trên đĩa; WORKLOG.md ghi bằng chứng, lỗi, cách đã thử. Chỉ phiên Sonnet chính cập nhật hai file này. Subagent nhận ID nhiệm vụ, phạm vi, ràng buộc, tiêu chí; trả kết quả và bằng chứng, không sửa file tiến độ. Nếu có công cụ task tích hợp, đồng bộ theo ID T01, T02... và không tạo task trùng.

Trạng thái: `[ ] [TODO]`, `[ ] [DOING]`, `[ ] [VERIFY]`, `[ ] [BLOCKED]`, `[x] [DONE]`.

**Bắt đầu nhiệm vụ nhiều bước:** đọc TODO.md → đọc phần WORKLOG.md liên quan khi cần → chia thành nhiệm vụ có đầu ra kiểm chứng được → chọn nhiệm vụ đủ điều kiện, đánh dấu DOING → làm tiếp trong phạm vi đã giao, không hỏi lại sau mỗi bước.

**Mỗi nhiệm vụ:** xác định tiêu chí và cách kiểm tra → thu thập bằng chứng/tái hiện lỗi khi cần → triển khai → tự xem diff so với yêu cầu và các trường hợp biên → chạy kiểm tra phù hợp → nếu lỗi, chẩn đoán và sửa → đạt thì ghi bằng chứng, chuyển DONE → cập nhật "Tiếp tục từ đây", sang nhiệm vụ sẵn sàng tiếp theo.

**Chỉ đánh DONE khi:** đạt tiêu chí; đã kiểm chứng phù hợp loại việc; không còn lỗi liên quan đã biết; đã ghi kết quả thực tế. Code đã viết nhưng chưa kiểm tra → VERIFY. Thiếu môi trường/quyền/thông tin → BLOCKED kèm điều kiện để tiếp tục.
- Không báo pass khi chưa chạy; kiểm tra dự kiến không phải kiểm tra đã làm.
- Không xóa, skip hay làm yếu test để có kết quả xanh.
- Chạy test/lint/typecheck/build phù hợp phạm vi; kiểm tra bắt buộc (`make test`) tại mốc phù hợp, không chạy lại toàn bộ sau mỗi sửa nhỏ.
- Thay đổi ảnh hưởng nhiệm vụ đã DONE → mở lại đúng nhiệm vụ đó để kiểm chứng.

**Tự debug có giới hạn:** khi kiểm tra lỗi, ghi lỗi + bằng chứng ngắn; đọc các cách đã thử trong WORKLOG.md trước; sửa theo giả thuyết có căn cứ; chạy lại kiểm tra liên quan. Sau hai hướng khác nhau không tiến triển: tóm tắt điều đã biết/còn thiếu, giao sonnet-high (chẩn đoán/logic phức tạp) hoặc opus-architect (quyết định kiến trúc mới). Không tăng model để xử lý thiếu quyền hoặc dữ liệu. Agent trả BLOCKED → không gọi lại y nguyên khi chưa có bằng chứng mới; ghi blocker và điều kiện mở lại; làm nhiệm vụ độc lập khác. Dừng khi phạm vi đã xong hoặc chỉ còn blocker thực sự; không tự mở rộng phạm vi.

**Lưu trạng thái:** cập nhật TODO.md sau mỗi nhiệm vụ xong, lỗi/blocker quan trọng mới, thay đổi quyết định thiết kế, và trước khi bàn giao/kết thúc lượt. Không chờ sát lúc compact.

**Sau compact hoặc phiên mới:** đọc TODO.md → đối chiếu với file/code thực tế → chỉ đọc phần WORKLOG.md liên quan → tiếp tục từ bước dang dở → không làm lại việc DONE trừ khi có thay đổi ảnh hưởng. Viết tóm tắt không phải là đã compact; chỉ báo đã compact khi hệ thống xác nhận.

**Báo cáo ngắn:** đã xong; đang làm/chưa xong; kiểm tra đã chạy; blocker và bước tiếp theo.

## Compact Instructions

Khi compact, giữ: mục tiêu và phạm vi đang thực hiện; ID công việc đang làm và công việc tiếp theo; quyết định thiết kế và ràng buộc quan trọng; file đã sửa; kiểm tra đã chạy và kết quả; blocker và các cách debug thất bại cần tránh lặp lại; đường dẫn `TODO.md` và `WORKLOG.md` (thư mục gốc dự án).
