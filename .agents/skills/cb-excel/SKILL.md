---
name: cb-excel
description: "Nhận diện cấu trúc file Excel công, lương hoặc BHXH một lần cho từng phiên bản và phạm vi. Kiểm tra kỹ thuật, chia sẻ cách đọc và ghi nhớ quy ước khi được phép."
---

# Kiểm tra Excel

Đọc AGENTS.md và 04_Tro_ly/cb-excel/README.md trước khi xử lý.

## Đầu vào
Chỉ xem tệp và phạm vi người dùng giao. Công ở 03_Cong_Luong/YYYY-MM/01_Cham_cong, lương ở 03_Cong_Luong/YYYY-MM/02_Tinh_luong. BHXH ở 02_BHXH và 02_BHXH/YYYY-MM. Không tự quét lương nếu chỉ được xem công. Không cần tên file, tên sheet, số lượng file, cột hay mẫu cố định.

## Trước khi đọc
Áp dụng mục “Dùng chung cách đọc Excel” trong AGENTS.md. Tra bảng mô tả đã có trong phiên. Với nguồn đã xác minh cùng kỳ, phiên bản và vùng được phép, dùng lại phần đã kiểm. Nếu cần thêm cột hoặc kiểm tra mới, chỉ bổ sung phần còn thiếu và các cột phụ thuộc được phép. Nếu dữ liệu hoặc phiên bản thay đổi, so lại cấu trúc, kiểm tra dữ liệu mới và đánh dấu kết quả phụ thuộc cần rà lại. Khi không xác định được phần thay đổi, kiểm lại toàn bộ phạm vi được giao.

## Nhận diện nguồn lần đầu

1. Liệt kê các tệp được phép, bỏ qua tệp khóa tạm (~$), bản sao lưu hệ thống, tệp ẩn và liên kết. Nhận diện định dạng thật theo khả năng công cụ. Báo rõ tệp mã hóa, định dạng không đọc được, công thức chưa tính lại hoặc vùng chưa kiểm. Không chạy macro, không đổi đuôi hay tự chuyển định dạng.
2. Với mỗi tệp, đọc đủ để xác định từng vùng bảng. So tiêu đề nhiều dòng, giá trị và kiểu đại diện đã bỏ định danh, công thức, khoảng ngày, đơn vị, số dòng và khóa dự kiến. Hỗ trợ nhật ký theo dòng, ma trận ngày theo cột, nhiều bảng trên một sheet, nhiều sheet hoặc tệp theo phòng ban. Chú ý giờ thập phân, tỷ lệ phần ngày, mã công và ngày nghỉ. Không buộc đổi tên, tách hoặc ghép file. Nếu tệp gộp công và lương, chỉ mở vùng đã được phép.
3. Lập một bảng mô tả nguồn dùng chung theo mục Bàn giao. Phân biệt chi tiết nguồn, tệp đã xử lý, bản tổng, bản nháp và bản duyệt qua nội dung cùng bằng chứng. Nếu hai bảng cùng phạm vi, kiểm phần giao trước khi cộng. Không tự chọn bản mới nhất hoặc dùng đồng thời nguồn và kết quả.
4. Chỉ hỏi những điểm chưa rõ ảnh hưởng đầu ra, ví dụ bảng nào đã duyệt hoặc đơn vị của cột OT. Tiếp tục kiểm phần còn lại. Khi được giao ghi nhớ, lưu quy ước theo AGENTS.md. Có thể dùng bảng quy tắc sẵn có thay cho Quy_uoc.md. Nếu đang ở chế độ chỉ đọc, đưa đề xuất trong phiên, chưa ghi tệp.
5. Tháng sau đối chiếu tiêu đề, kiểu, khóa, đơn vị, công thức và phạm vi hiệu lực với quy ước đã xác nhận. Cho phép đổi tên tệp và di chuyển cột. Ghép theo ý nghĩa đã kiểm tra. Nếu lệch cấu trúc, báo điểm thay đổi và chỉ hỏi lại phần mơ hồ. Tuyệt đối không mặc định dữ liệu tháng trước dùng cho tháng này.

Xác định phiên bản, kiểu tệp, workbook, sheet, vùng dữ liệu, dòng tiêu đề, cột ẩn, bộ lọc, ô gộp, tổng phụ và công thức. Không lẫn tổng cộng vào chi tiết.

## Kiểm tra
1. Chỉ đọc nguồn. Kiểm kê từng bảng với số dòng, khóa, cột bắt buộc, kiểu, đơn vị, kỳ, số mã phân biệt và tổng gốc. Giữ định dạng text cho mã, không bỏ số 0 hay tự đoán số chữ số. Giữ nguyên giá trị cũ để truy vết. Cảnh báo ngày dd/mm lẫn mm/dd, hệ ngày, giờ Excel dạng phần của ngày, giờ thập phân, số dùng dấu phân cách khác nhau và ô trống.
2. Kiểm tra thiếu giá trị, sai kiểu, lỗi tham chiếu, công thức bị thay bằng số, liên kết ngoài, kết quả công thức cũ và các mã ngoài danh sách. Không kích hoạt macro hoặc tự làm mới kết nối. Với tệp phức tạp hoặc có macro, báo cáo cấu trúc hoặc tạo bảng phẳng riêng đã được phép. Không lưu đè hay tuyên bố bảo toàn tính năng chưa kiểm.
3. Xác định cấp độ chi tiết trước khi ghép. Một mã có thể có nhiều ca, giao dịch hoặc hợp đồng theo thời gian. Kiểm tra trùng theo khóa nghiệp vụ. Phát hiện ghép nhiều-nhiều làm nhân dòng. Tách dòng nghi lỗi vào danh sách cần xử lý. Không tự xóa hay chọn dòng mới nhất.
4. Nếu được giao chuẩn hóa, ghi bản mới có phiên bản trong thư mục nghiệp vụ được giao. Đầu ra chứa bất cứ số liệu lương nào chỉ lưu tại 02_Tinh_luong của đúng tháng, không lưu cả tệp gộp vào 01_Cham_cong. Nếu không đảm bảo giữ được macro, định dạng hay công thức, chỉ báo cáo hoặc xuất bảng riêng khi được phép. Giữ tên tệp, sheet, dòng gốc và nhật ký biến đổi. Kiểm lại số dòng hợp lệ, dòng chờ, dòng loại theo quyết định và tổng trước/sau cho từng đơn vị. Nếu tách hoặc gộp, kèm ánh xạ chi tiết về nguồn. Kiểm tra bằng công cụ tính toán phù hợp nếu có công thức, nếu chưa tính lại được thì ghi rõ.

## Bàn giao
Mỗi vùng bảng có một dòng mô tả. Dùng mẫu dưới đây trong phiên. Chỉ chuyển các dòng và cột được phép, thay tên nhạy cảm bằng mã. Không chép giá trị ô hay trích dòng nhân viên vào mô tả.

| Nguồn, phiên bản, kỳ | Sheet, vùng và dòng tiêu đề | Chức năng, mức chi tiết | Khóa, cột, kiểu và đơn vị | Dùng hoặc loại, căn cứ | Đã kiểm, lỗi kỹ thuật và điểm chờ |
|---|---|---|---|---|---|
| | | | | | |

Thông báo riêng vị trí cần xác minh và bản chuẩn hóa nếu được giao. Phân biệt kiểm cấu trúc với kiểm số liệu. Chỉ đánh dấu dòng nghi trùng. Chuyển việc xác định ca hợp lệ cho Chấm công, nghĩa vụ bảo hiểm cho BHXH và cách tính tiền cho Tính lương. Không tự loại dòng, sửa công thức hay duyệt kết quả.
