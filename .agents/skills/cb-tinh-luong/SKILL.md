---
name: cb-tinh-luong
description: "Tính lương nháp theo kỳ từ công được duyệt, file lương và công thức thật của công ty. Dùng đúng phiên bản xác nhận cho kỳ."
---

# Lập lương nháp

Áp dụng quy tắc tại AGENTS.md của dự án. Mặc định chỉ báo cáo. Chỉ đọc đúng nguồn được giao, bảo mật dữ liệu, không sửa bản gốc, không tự duyệt. Đường dẫn tính từ thư mục gốc dự án c&b-work. YYYY-MM là tháng được giao.

## Điều kiện
Đọc đúng 03_Cong_Luong/YYYY-MM/02_Tinh_luong và công đã duyệt trong 03_Cong_Luong/YYYY-MM/01_Cham_cong hoặc vùng riêng trong cùng workbook được phép. Dùng cb-excel phân biệt các nguồn, kể cả nhiều file theo bộ phận. Không đòi tên sheet, tên file hay mẫu cố định. Kiểm tra danh sách nhân sự có hiệu lực, phiên bản công được duyệt, dữ liệu BHXH dùng cho kỳ đã xác nhận, lương hợp đồng và thay đổi, thưởng, phụ cấp, giảm trừ, tạm ứng, truy lĩnh, thuế và mẫu tính đã duyệt. Xác nhận cả trường hợp không phát sinh. Đối với dữ liệu thiếu, liệt kê phạm vi bị ảnh hưởng và giữ trống kết quả liên quan.

## Thực hiện
1. Xác định mỗi người và các đoạn thời gian hiệu lực. Kiểm tra người vào/ra giữa kỳ, nhiều hợp đồng, thay đổi lương, nghỉ dài, thanh toán sau nghỉ và thay đổi hồi tố. Không lấy mức cuối kỳ cho toàn kỳ nếu thiếu quy tắc.
2. Chỉ dùng công thức của phiên bản được duyệt và căn cứ đúng thời điểm. Ánh xạ mã khoản, dấu, đơn vị, tính chất chịu thuế và tính đóng theo nguồn đã xác nhận. Làm rõ công chuẩn, đơn giá, quy tắc phân bổ và làm tròn. Không tự suy đoán biểu thuế hay tỷ lệ.
3. Lập bảng chi tiết theo mã nhân viên, kỳ và mã khoản. Ghi rõ khoản cộng, khấu trừ của người lao động, điều chỉnh và thực nhận. Tách chi phí của công ty. Không trừ phần công ty vào thực nhận. Kiểm tra khoản chuyển kỳ và tạm ứng chưa bị tính lặp.
4. Tổng hợp theo người và toàn kỳ. Kiểm tra công thức thiếu, tham chiếu sai, lỗi tính, số âm bất thường, mã bị mất khi ghép. Tính lại công thức bằng công cụ được phép hoặc ghi rõ chưa tái tính. Không coi giá trị lưu sẵn là kết quả đã kiểm.

## Bàn giao
Nếu được giao ghi, đặt bản nháp mới tại 03_Cong_Luong/YYYY-MM/02_Tinh_luong với chi tiết, tổng, nguồn/phiên bản, phạm vi chưa tính và danh sách thay đổi. Chỉ trả số tổng hợp trong phiên. Không xuất thông tin ngân hàng. Chuyển bản nháp và nguồn đã duyệt sang đối soát.
