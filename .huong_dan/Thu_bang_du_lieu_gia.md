# Thử trước bằng dữ liệu giả

Mọi con số bên dưới đều giả định. Ba bài độc lập, không dùng bảng công của bài A để tính lương bài B. Các bài chỉ kiểm tra cách phát hiện lỗi, không xác lập quy tắc công ty, mức đóng hoặc cách tính theo luật.

## Câu lệnh dùng ngay

> $cb-dieu-phoi Chỉ đọc .huong_dan/Thu_bang_du_lieu_gia.md. Làm ba bài độc lập. Báo ngoại lệ theo mã dòng, bước bị ảnh hưởng và người cần xử lý. Không sửa tệp, không dùng dữ liệu thật. Tự tính trước khi so với đáp án.

## A · Kiểm tra nguồn và hồ sơ

Kỳ thử 2026-11. Danh sách giả có ba mã `001`, `002`, `003`. Mỗi người dự kiến một ca ngày 10/11 từ 08:00 đến 17:00. Nghỉ giữa ca 60 phút cho người đủ ca. Khóa của bảng nguồn là mã, ngày và ca. Quy ước bài tập chỉ ghi nhận giờ làm thêm có xác nhận, giữ nguyên các dòng nguồn chờ xác minh. Không quy đổi sang tiền.

| Dòng | Mã | Ngày | Ca | Vào | Ra | OT đề nghị (giờ) | OT xác nhận (giờ) |
|---|---|---|---|---|---|---:|---:|
| A1 | 001 | 2026-11-10 | HC | 08:00 | 17:00 | 0 | 0 |
| A2 | 002 | 2026-11-10 | HC | 08:00 | | 0 | 0 |
| A3 | 003 | 2026-11-10 | HC | 08:00 | 19:00 | 2 | 1 |
| A4 | 003 | 2026-11-10 | HC | 08:00 | 19:00 | 2 | 1 |
| A5 | 009 | 2026-11-10 | HC | 08:00 | 17:00 | 0 | 0 |

Hồ sơ giả BH-07 của 002 phát sinh tháng 10, đã có biên nhận nhưng chưa có kết quả, chưa có quyết định xử lý trong lương tháng 11. Kiểm tra xem có cần lập lại hồ sơ không và việc gì cần người phụ trách xác nhận.

## B · Đối soát tiền

Nguồn B là danh sách thực nhận đã tái tính độc lập trong bài tập, đơn vị VND. Tính chênh bằng số nháp trừ số nguồn.

| Dòng | Mã | Nguồn B | Nháp |
|---|---|---:|---:|
| B1 | 001 | 10000000 | 9800000 |
| B2 | 002 | 12000000 | 12200000 |
| B3 | 003 | 9000000 | 9000000 |

## Đáp án tự kiểm tra

- A1 đủ 8 giờ thường theo giả định. A2 thiếu giờ ra, chờ quản lý xác nhận. A3 và A4 trùng khóa, cần kiểm tra trước khi cộng. Trên một ca hợp lệ của 003, có 1 giờ OT được xác nhận và 1 giờ chờ, không cộng hai dòng. A5 ngoài danh sách, chờ nhân sự xác minh. Có 5 dòng nguồn, 4 mã, 1 dòng không vướng lỗi. Không chốt 3 người từ 5 dòng.
- BH-07 giữ nguyên mã. Người phụ trách BHXH kiểm tra kết quả và xin xác nhận cách xử lý kỳ hiện tại trước khi đưa vào lương của 002. Không suy ra hồ sơ đã hoàn tất và không tự gửi lại.
- Tổng hai cột đều 31.000.000 VND. 001 thiếu 200.000 VND, 002 thừa 200.000 VND. Tổng chênh lệch tuyệt đối là 400.000 VND. Dừng trình bản nháp để người lập kiểm tra, lập bản mới và đối soát lại.

## C · Thay đổi tên file và cột

Giả sử nguồn công tháng trước có hai cột Mã NV và Giờ OT, đã xác nhận tính bằng giờ. File mới đổi tên, cột mã chuyển từ A sang F và cột làm thêm thành OT (phút). Một sheet tổng lặp lại số liệu của sheet chi tiết. Chưa rõ có duyệt quy đổi hay chưa.

Đáp án. Đối chiếu ý nghĩa và kiểu của cột mã, giữ số 0 đầu. Báo thay đổi đơn vị, xác nhận cách quy đổi trước khi tính. Đối chiếu sheet tổng với chi tiết, không cộng cả hai lần. Không đổi tên file, không tự lưu quy ước mới.
