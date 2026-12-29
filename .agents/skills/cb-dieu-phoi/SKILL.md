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

1. Chọn 03_Cong_Luong/YYYY-MM. Xác định khoảng công, nhóm, ngày trả và các nguồn tương ứng khi cần. Đọc quy ước đã được lưu nếu có. Dùng cb-excel cho đúng thư mục được chỉ định. Lần đầu chỉ lập danh sách nguồn, vai trò, điểm chưa rõ và đề xuất cách đọc. Phân biệt thiếu dữ liệu với không phát sinh.
2. Dùng cb-cham-cong cho công. Dùng cb-bhxh cho sổ sự kiện xuyên tháng và phần cần xác nhận trước khi tính lương. Nếu có vướng mắc về hiệu lực, dùng cb-phap-ly với câu hỏi đã bỏ định danh.
3. Chỉ khi được giao tính lương, dùng cb-tinh-luong sau khi công, khoản phát sinh, cách xử lý bảo hiểm và quy tắc đã được xác nhận cho đúng phiên bản. Không ép người dùng tạo riêng một tệp cho mỗi phần. Phạm vi thiếu căn cứ thì liệt kê phần chờ.
4. Dùng cb-doi-soat cho chênh lệch từng mã và tổng. Nếu người dùng chỉ yêu cầu so sánh, không tự lập bản lương mới. Bản công đổi có thể ảnh hưởng BHXH, lương và đối soát. Lương đổi cần đối soát lại. Giữ lịch sử sau chốt.
5. Tóm tắt cho người dùng việc xong, đang vướng, việc tiếp theo và nơi lưu. Mỗi đầu ra chỉ có một chủ ghi. Người có thẩm quyền duyệt, chốt, nộp hồ sơ và thực hiện chuyển tiền.
