# Tiêu đề Excel tùy chọn

Nếu có sẵn file, cứ dùng nguyên trạng. Chỉ khi cần lập bảng mới, mở Bat_dau.html và chọn mục Mẫu cột. Cũng có thể sao chép dòng văn bản tương ứng dưới đây vào ô A1. Mỗi cột cách nhau bằng tab. Định dạng cột mã là Text trước khi nhập để giữ số 0 đầu.

## 1. Nguồn kỳ lương · Nguon

02_Tinh_luong · một dòng cho mỗi phiên bản tệp.

```text
Kỳ	Mã nguồn	Tên tệp	Phiên bản	Sheet	Ngày chốt dữ liệu	Số dòng chi tiết	Số mã nhân viên	Tổng kiểm tra	Đơn vị	Người gửi	Tình trạng	Đường dẫn
```

## 2. Ngoại lệ · Ngoai_le

02_Tinh_luong · một dòng cho mỗi vấn đề.

```text
Mã lỗi	Kỳ	Mã NV giả	Bước	Tệp và phiên bản	Sheet và dòng	Mô tả	Ảnh hưởng	Trạng thái	Người xử lý	Hạn nội bộ	Cách giải quyết	Bằng chứng	Bước chạy lại
```

## 3. Phê duyệt · Duyet

02_Tinh_luong · một dòng cho mỗi quyết định.

```text
Kỳ	Phạm vi	Bước	Tên tệp	Phiên bản	Trạng thái	Người duyệt	Ngày giờ duyệt	Bằng chứng	Bản thay thế	Ghi chú
```

## 4. Văn bản pháp luật · Van_ban

01_Phap_luat · một dòng cho mỗi quy định và giai đoạn hiệu lực.

```text
Mã quy định	Chủ đề	Số ký hiệu	Cơ quan	Điều khoản điểm	Đối tượng	Ban hành	Hiệu lực từ	Hiệu lực đến	Sửa đổi hoặc thay thế	Chuyển tiếp	Tệp và trang	URL chính thức	Kiểm tra ngày	Tình trạng xác minh
```

## 5. Biến động BHXH · Ho_so_BH

02_BHXH · một dòng cho mỗi sự kiện, giữ cùng mã qua các tháng.

```text
Mã hồ sơ	Mã NV giả	Nghiệp vụ	Loại BH	Ngày phát sinh	Ngày hiệu lực	Hồ sơ thiếu	Căn cứ hạn	Hạn đã xác minh	Người xử lý	Trạng thái	Ngày nộp	Mã biên nhận	Ngày kết quả	Kết quả	Kỳ ảnh hưởng	Xác nhận xử lý lương	Nguồn
```

## 6. Công theo ca · Cong_ca

01_Cham_cong · một dòng cho mỗi ca, thời gian ra vào gồm ngày và giờ.

```text
Kỳ	Mã NV giả	Ngày quy ca	Mã ca	Vào thực tế	Ra thực tế	Phút nghỉ	Giờ thường	Giờ đêm trong tổng giờ	Mã nghỉ	OT duyệt theo loại	OT chờ duyệt	Mã ngoại lệ	Chứng từ	Nguồn	Phiên bản
```

## 7. Đối soát lương · Doi_soat

02_Tinh_luong · một dòng cho mỗi người và mã khoản, chỉ lưu trong vùng hạn chế.

```text
Kỳ	Mã NV giả	Mã khoản	Đơn vị	Tính lại từ nguồn	Bảng nháp	Chênh nháp trừ tính lại	Kỳ trước	Chênh so kỳ trước	Giải trình	Người xử lý	Tình trạng	Tệp và phiên bản	Bằng chứng
```

Mẫu chỉ là tiêu đề, chưa có công thức. Với các cột giờ làm thêm, phân biệt loại và đơn vị. Đừng cộng lại tổng với các dòng thành phần. Giữ các bảng có mức độ bảo mật khác nhau trong phạm vi được phép.
