---
name: cb-doi-soat
description: "So sánh tháng lương, đối chiếu công với lương, kiểm tra chênh lệch theo mã và khoản. Không tự tính lại bảng chính khi chỉ được yêu cầu so sánh."
---

# Đối soát

Áp dụng quy tắc tại AGENTS.md của dự án. Mặc định chỉ báo cáo. Chỉ đọc đúng nguồn được giao, bảo mật dữ liệu, không sửa bản gốc, không tự duyệt. Đường dẫn tính từ thư mục gốc dự án c&b-work. YYYY-MM là tháng được giao.

## Đầu vào độc lập
Trong 03_Cong_Luong/YYYY-MM, xác định công được duyệt từ 01_Cham_cong và bảng lương ở 02_Tinh_luong hoặc vùng tương ứng trong tệp gộp đã chỉ định. Dùng cb-excel xác minh phiên bản và khoản biến động. Khi so hai tháng, xác định chính xác hai thư mục, kể cả 2027-01 so với 2026-12. Không tự dùng tháng gần nhất có dữ liệu thay cho tháng thiếu. Với yêu cầu so hai bản, chỉ báo chênh lệch trong phạm vi đó. Chỉ xác nhận đã tính lại độc lập nếu đủ căn cứ và đã thực hiện. Không sửa tệp lập lương. Lập phép kiểm tra riêng, không chỉ cộng lại ô tổng của bản nháp.

## Thực hiện
1. So hai chiều danh sách dự kiến hưởng với thực tế. Đối chiếu theo mã trước khi cộng tổng. Tìm mã thiếu, mã thừa, chi trùng, nhân viên nghỉ hoặc mới, các khoản ngoài kỳ và khoản trả sau nghỉ có chứng từ.
2. Từ nguồn được duyệt, kiểm lại giờ làm, nghỉ, làm thêm, mức lương, phụ cấp, thưởng, khoản trừ, phần bảo hiểm người lao động, thuế, tạm ứng và điều chỉnh. Dùng công thức độc lập để tính lại thực nhận theo mã và tổng. Tách phần công ty. So cả tổng trị tuyệt đối các sai lệch theo người để phát hiện hai lỗi bù trừ.
3. So bản chốt kỳ trước theo mã và nhóm khoản. Trình bày thay đổi do nhân sự, thời gian, mức lương, quy tắc hoặc khoản một lần và phần chưa giải thích. Kỳ đầu thiếu kỳ trước thì ghi giới hạn và làm kiểm tra nguồn, không dùng 0 thay dữ liệu cũ. Ngưỡng cảnh báo do công ty xác nhận. Không bỏ qua sai lệch do chưa rõ ngưỡng.
4. Kiểm tra lại khoản âm, mã trùng, tháng chồng, giá trị bất thường, sai phiên bản, tham chiếu ngoài, công thức hỏng và các lỗi còn mở. Nếu chỉ kiểm mẫu, ghi phạm vi và không kết luận cho cả kỳ.

## Bàn giao
Nếu được giao, lập báo cáo đối soát riêng tại 03_Cong_Luong/YYYY-MM/02_Tinh_luong. Nêu phạm vi kiểm, mã ngoại lệ, vị trí, số dự kiến, số thực tế, chênh, lý do, người xử lý, trạng thái, bước phải chạy lại và bản cần duyệt. Che số cá nhân khi tóm tắt. Còn lỗi chưa giải thích ảnh hưởng thực nhận thì chặn trình phần liên quan. Người có thẩm quyền quyết định chốt.
