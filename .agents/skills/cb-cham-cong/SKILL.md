---
name: cb-cham-cong
description: "Tổng hợp hoặc kiểm tra chấm công, lịch ca, phép và tăng ca từ file thực tế của tháng. Hỗ trợ cả bảng ngày dạng ngang và nhật ký theo dòng."
---

# Tổng hợp công

Áp dụng quy tắc tại AGENTS.md của dự án. Mặc định chỉ báo cáo. Chỉ đọc đúng nguồn được giao, bảo mật dữ liệu, không sửa bản gốc, không tự duyệt. Đường dẫn tính từ thư mục gốc dự án c&b-work. YYYY-MM là tháng được giao.

## Đầu vào
Mốc đầu và cuối kỳ công, danh sách nhân sự và thời gian làm việc có hiệu lực, lịch ca, lịch nghỉ, lượt ra vào, đơn nghỉ, phê duyệt tăng ca và quy tắc đã xác nhận. Tìm trong 03_Cong_Luong/YYYY-MM/01_Cham_cong, dùng cb-excel xác định nguồn. Không bắt buộc từng loại dữ liệu có tệp riêng. Nếu ngày nằm trên cột, xác định dòng tiêu đề, tháng, ý nghĩa từng ký hiệu và đổi về chi tiết trong bộ nhớ để kiểm. Nếu chỉ có bảng tổng, nêu rõ chỉ đối chiếu được mức tổng. Không suy diễn từng lượt vào ra. Giữ đơn vị phút, giờ và ngày tách biệt.

## Thực hiện
1. Tạo danh sách ca dự kiến theo mã nhân viên, ngày quy ca và mã ca hoặc ID ca. Kiểm tra mã lạ, ca trùng, ngày ngoài hợp đồng, đổi ca, ca qua nửa đêm và mốc cuối kỳ. Không tự chuyển số giờ lệch ngày sang kỳ mới.
2. Ghép sự kiện theo quy tắc ghép cặp đã duyệt. Nhận diện thiếu vào/ra, lượt lặp, giao ca, giờ nghỉ, trùng với nghỉ phép và đơn chưa duyệt. Không mặc định đủ công hoặc vắng cả ngày khi thiếu lượt.
3. Tách giờ thường, giờ ban đêm, giờ làm thêm theo loại và trạng thái duyệt, nghỉ theo mã. Ghi nhận giờ chờ xác nhận riêng. Không cộng hai lần khoảng giao nhau. Chỉ quy đổi thành công khi có quy tắc theo ca và căn cứ áp dụng.
4. Đối chiếu chi tiết từng ca với tổng theo mã và toàn kỳ. So lịch dự kiến với ca đã khớp và ca chờ. Tách chênh lệch do làm tròn. Kiểm soát người mới, nghỉ việc, nghỉ dài ngày cần chuyển BHXH và các ca vắt kỳ.

## Bàn giao
Trong 03_Cong_Luong/YYYY-MM/01_Cham_cong nếu được giao ghi, gồm chi tiết theo ca, tổng theo mã, giờ làm thêm đã duyệt và chờ duyệt, ngoại lệ có vị trí nguồn. Ghi phạm vi chưa đủ điều kiện. Chỉ chuyển phiên bản đã được người phụ trách duyệt sang lương.
