---
name: cb-doi-soat
description: "So sánh các kỳ, đối chiếu công với lương hoặc kiểm tra độc lập bảng nháp theo từng mã và khoản từ nguồn đã duyệt. Báo sai lệch, giữ nguyên bản nháp."
---

# Đối soát lương

Đọc AGENTS.md và 04_Tro_ly/cb-doi-soat/README.md trước khi xử lý.

## Đầu vào độc lập
Trong 03_Cong_Luong/YYYY-MM, xác định công được duyệt từ 01_Cham_cong và bảng lương ở 02_Tinh_luong hoặc vùng tương ứng trong tệp gộp đã chỉ định. Dùng bảng mô tả nguồn theo mục “Dùng chung cách đọc Excel” trong AGENTS.md để định vị cột. Trực tiếp kiểm tra đúng nguồn, phạm vi, bằng chứng duyệt và phiên bản. Không dựa vào tổng có sẵn, kết luận kiểm tra hoặc kết quả trung gian của người lập để chứng minh tính đúng. Khi so hai tháng, xác định chính xác hai thư mục, kể cả 2027-01 so với 2026-12. Không tự dùng tháng gần nhất có dữ liệu thay cho tháng thiếu. Với yêu cầu chỉ so hai bản, báo chênh lệch trong phạm vi được giao rồi dừng. Không yêu cầu đủ nguồn để lập lương hoặc coi việc so hai bản là kiểm tra độc lập. Chỉ xác nhận đã tính lại độc lập nếu đủ căn cứ và đã thực hiện. Không sửa tệp lập lương. Lập phép kiểm tra riêng, không chỉ cộng lại ô tổng của bản nháp.

## Thực hiện
1. So hai chiều danh sách dự kiến hưởng với thực tế. Đối chiếu theo mã trước khi cộng tổng. Tìm mã thiếu, mã thừa, chi trùng, nhân viên nghỉ hoặc mới, các khoản ngoài kỳ và khoản trả sau nghỉ có chứng từ.
2. Từ nguồn được duyệt, kiểm lại giờ làm, nghỉ, làm thêm, mức lương, phụ cấp, thưởng, khoản trừ, phần bảo hiểm người lao động, thuế, tạm ứng và điều chỉnh. Dùng phép tính riêng theo quy tắc đã duyệt để tính lại thực nhận theo mã và tổng. Không sao chép công thức từ bản nháp làm phép kiểm. Tách phần công ty. So cả tổng trị tuyệt đối các sai lệch theo người để phát hiện hai lỗi bù trừ.
3. So bản chốt kỳ trước theo mã và nhóm khoản. Trình bày thay đổi do nhân sự, thời gian, mức lương, quy tắc hoặc khoản một lần và phần chưa giải thích. Kỳ đầu thiếu kỳ trước thì ghi giới hạn và làm kiểm tra nguồn, không dùng 0 thay dữ liệu cũ. Ngưỡng cảnh báo do công ty xác nhận. Không bỏ qua sai lệch do chưa rõ ngưỡng.
4. Kiểm tra lại khoản âm, mã trùng, tháng chồng, giá trị bất thường, sai phiên bản, tham chiếu ngoài, công thức hỏng và các lỗi còn mở. Nếu chỉ kiểm mẫu, ghi phạm vi và không kết luận cho cả kỳ.

## Bàn giao
Nếu được giao, lập báo cáo đối soát riêng tại 03_Cong_Luong/YYYY-MM/02_Tinh_luong. Nêu phạm vi kiểm, mã ngoại lệ, vị trí, số dự kiến, số thực tế, chênh, lý do, người xử lý, trạng thái, bước phải chạy lại và bản cần duyệt. Che số cá nhân khi tóm tắt. Còn lỗi chưa giải thích ảnh hưởng thực nhận thì chặn trình phần liên quan. Chuyển lỗi về bước tạo ra sai lệch. Khi nhận bản mới, kiểm lại phần bị ảnh hưởng và tổng liên quan. Phân biệt đã tính lại bằng phép kiểm riêng với đã có người khác kiểm tra. Người có thẩm quyền quyết định chốt.
