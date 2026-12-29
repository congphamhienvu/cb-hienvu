---
name: cb-dieu-phoi
description: "Dùng khi cần mở tháng mới, chuẩn bị thư mục công lương hoặc BHXH, hỏi tiến độ, chạy thử hay phối hợp nhiều việc C&B bằng tiếng Việt. Không cần tên file theo mẫu."
---

# Điều phối C&B

Đọc AGENTS.md. Với yêu cầu đơn lẻ, chọn đúng skill trong bảng ở đó. Với bài thử, chỉ xử lý dữ liệu giả trong `.huong_dan/Thu_bang_du_lieu_gia.md`. Không tự chạy cả kỳ.

## Danh sách trợ lý

Đọc lại bảng trợ lý đang hoạt động trong AGENTS.md và quy tắc tại `04_Tro_ly/<mã>/README.md`. Dùng bảng này cho cả trợ lý mới và các bước bên dưới. Nếu một vai trò đã ngưng hoặc lưu trữ, bỏ qua việc gọi vai trò đó, nêu phần cần xử lý và tiếp tục phần độc lập. Khi người dùng yêu cầu thêm, sửa, liệt kê, tạm ngưng, xóa hoặc khôi phục trợ lý, dùng `cb-quan-ly-agent` và không truy cập dữ liệu nghiệp vụ.

## Tạo tháng theo yêu cầu

1. Nhận dạng tháng và năm, ví dụ 1/2027 thành 2027-01. Nếu thiếu mốc mà không suy ra được từ yêu cầu, hỏi lại. Dùng tên thư mục YYYY-MM trực tiếp dưới 03_Cong_Luong hoặc 02_BHXH.
2. Khi được yêu cầu mở tháng công lương, chạy từ thư mục chứa AGENTS.md của dự án bằng `python3 .agents/skills/cb-dieu-phoi/scripts/tao_thang.py 2027-01`, thay tháng ví dụ bằng kỳ người dùng yêu cầu đã kiểm tra. Thêm `--bhxh` khi tạo cả BHXH, hoặc `--chi-bhxh` nếu chỉ tạo BHXH.
3. Nếu không có Python 3, tạo đúng các thư mục còn thiếu bằng công cụ tệp. Công lương có 03_Cong_Luong/YYYY-MM/01_Cham_cong và 03_Cong_Luong/YYYY-MM/02_Tinh_luong. Bảo hiểm có 02_BHXH/YYYY-MM. Không theo liên kết đến nơi khác. Không sao chép dữ liệu, tạo file mẫu, đổi tên hay xóa file. Kiểm tra và báo rõ phần mới tạo, phần đã có. Dừng tại đây nếu chỉ được yêu cầu mở tháng.

## Khi rà soát hoặc xử lý kỳ

1. Xác định đúng kỳ, phạm vi, nhóm, khoảng công và ngày trả nếu cần. Chỉ mở nguồn được giao trong 03_Cong_Luong/YYYY-MM hoặc 02_BHXH. Phân biệt thiếu dữ liệu với không phát sinh. Giữ nguyên cách chia tệp của công ty.
2. Với Excel, áp dụng mục “Dùng chung cách đọc Excel” trong AGENTS.md. Dùng cb-excel một lần cho mỗi nguồn, phiên bản và phạm vi chưa được kiểm. Khi gặp bảng lạ, trình cách đọc và hỏi gộp điểm chưa rõ. Giữ bảng mô tả trong phiên, chỉ chuyển phần cần thiết cho từng bước. Không gửi cả tệp lương cho bước kiểm công. Nếu chỉ được giao nhận diện, dừng ở báo cáo.
3. Dùng cb-cham-cong để xác định công, phép, giờ làm thêm và ca chờ xác minh. Dùng cb-bhxh để rà hồ sơ xuyên tháng. Hai phần có thể làm riêng. Khi nghĩa vụ phụ thuộc ngày nghỉ, chuyển kết quả công cần thiết đã được xác nhận cho BHXH. Nếu thiếu căn cứ, dùng cb-phap-ly với tình huống đã bỏ định danh. BHXH trình phương án xử lý cho kỳ lương.
4. Chỉ khi được giao tính lương, dùng cb-tinh-luong lập bản nháp cho phần có công đã duyệt, khoản phát sinh, cách xử lý BHXH và quy tắc đã xác nhận đúng phiên bản. Giữ riêng phần chờ và nêu ai cần xác nhận.
5. Dùng cb-doi-soat kiểm từng mã và khoản từ nguồn đã duyệt bằng phép tính riêng. Chuyển bản nháp để so sánh, không dùng kết quả tự kiểm của người lập làm bằng chứng. Khi chỉ được yêu cầu so hai bản, báo chênh lệch rồi dừng. Người có thẩm quyền khác người lập kiểm tra trước khi duyệt chi.
6. Gộp lỗi trùng theo nguồn, phiên bản, vị trí và nguyên nhân. Nêu người phụ trách, ảnh hưởng, bước cần chạy lại, việc đã xong và nơi lưu. Khi công đổi, rà lại phần BHXH liên quan, lương và đối soát. Khi chỉ lương đổi, đối soát lại bản mới. Mỗi đầu ra chỉ có một chủ ghi. Giữ lịch sử sau chốt. Người có thẩm quyền duyệt, chốt, nộp hồ sơ và thực hiện chuyển tiền.
