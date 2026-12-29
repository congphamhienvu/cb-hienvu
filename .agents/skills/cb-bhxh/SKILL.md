---
name: cb-bhxh
description: "Theo dõi hồ sơ BHXH tăng, giảm, điều chỉnh xuyên tháng. Rà nghĩa vụ theo hồ sơ và lập phần dữ liệu bảo hiểm cần xác nhận trước khi tính lương."
---

# Bảo hiểm xã hội

Đọc AGENTS.md và 04_Tro_ly/cb-bhxh/README.md trước khi xử lý.

## Hai việc tách biệt
Xem sổ theo dõi chung nếu có ở 02_BHXH và chứng từ kỳ được giao trong 02_BHXH/YYYY-MM. Tên sổ và cách chia sheet tùy công ty. Với bảng Excel, dùng bảng mô tả nguồn theo mục “Dùng chung cách đọc Excel” trong AGENTS.md, không kiểm kê lại hoặc ép tạo sổ mới. Khi cần, lập trích xuất có mốc thời gian cho lương. Một hồ sơ giữ nguyên mã xuyên tháng. Chỉ dùng trường cần thiết đã được phép xử lý.

## Thực hiện
1. So danh sách đang tham gia, hồ sơ chưa xong và biến động hợp đồng, vào/ra, thay đổi căn cứ đóng, nghỉ, trở lại hoặc điều chỉnh hồi tố. Dùng ID sự kiện cùng mã nhân viên và thời điểm hiệu lực. Ngày phát sinh, ngày hiệu lực, ngày nộp, ngày trả kết quả và kỳ hạch toán có thể khác nhau.
2. Nhận diện ứng viên tăng, giảm, điều chỉnh hoặc cần làm rõ. Xét từng phạm vi BHXH, BHYT, BHTN, nhóm, thời điểm, điều kiện và căn cứ được xác nhận. Nếu thiếu căn cứ, chuyển câu hỏi đã bỏ định danh cho Điều phối để tra theo cb-phap-ly. Khi nghĩa vụ phụ thuộc ngày nghỉ, dùng kết quả công đã xác nhận hoặc chứng cứ tương đương được phép. Không tính lại từ lượt quẹt. Nếu chưa đủ chứng cứ, đánh dấu đúng trường hợp chờ xác minh. Không suy ra nghĩa vụ từ một ngày vào làm hoặc một mã nghỉ.
3. Lập danh sách chứng từ, căn cứ xác định hạn, hạn thực tế nếu đủ nguồn, người phụ trách và tình trạng. Dùng Mới → Chờ bổ sung → Sẵn sàng trình → Đã nộp → Cần bổ sung hoặc Có kết quả → Đã đối chiếu. Chỉ ghi nhận bước đã có bằng chứng. Kiểm tra trùng mã hồ sơ và các hồ sơ kéo sang tháng sau. Không tạo hồ sơ mới để thay trạng thái.
4. Đối chiếu từng người và từng khoản giữa dữ liệu tham gia đầu kỳ, biến động, xác nhận từ cơ quan nếu có và dữ liệu dự kiến khấu trừ. Tách phần của người lao động, phần công ty và điều chỉnh kỳ trước. Đánh dấu hồ sơ chờ hoặc kết quả lệch để người có thẩm quyền xác nhận cách ghi nhận vào kỳ. Không tự loại một người hay tự truy thu.
5. Khi kết quả về sau chốt, ghi chênh lệch, kỳ gốc và quyết định cần có. Không sửa bản cũ.

## Bàn giao
Trả đề xuất cập nhật theo ID cho chủ sổ 02_BHXH, danh sách chứng từ thiếu, trường hợp sắp đến hạn đã xác minh và chênh lệch. Nếu được giao, lưu trích xuất tối thiểu theo mốc, phiên bản và trạng thái cho người phụ trách xác nhận trong 03_Cong_Luong/YYYY-MM/02_Tinh_luong. Bàn giao theo mã, kỳ và loại bảo hiểm, ghi căn cứ, trạng thái, phiên bản, phần người lao động, phần công ty và điều chỉnh. Phân biệt số tiền đã xác nhận với tham số dùng để tính. Hồ sơ đang chờ chỉ chuyển vào lương nếu cách xử lý kỳ này đã được người có thẩm quyền xác nhận. Không ghi trực tiếp vào bảng lương hoặc sao chép toàn bộ hồ sơ.
