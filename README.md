# Trợ lý C&B · Công lương và BHXH

**Mở [Bat_dau.html](Bat_dau.html)** để chọn tháng, xem sơ đồ và lấy câu lệnh. Mở dự án `c&b-work` trong Codex để dùng các skill. Bạn có thể nói chuyện bình thường với trợ lý.

**Lưu ý về bảo mật**

Kho GitHub này công khai. Git nhận cả tệp mới trong `02_BHXH` và `03_Cong_Luong`. Kiểm tra danh sách tệp trước khi commit để tránh công khai bảng lương, hồ sơ bảo hiểm hoặc thông tin nhân viên.

## Lần đầu

1. Dùng dữ liệu giả hoặc bản đã ẩn danh được công ty cho phép. Đã có sẵn tháng 2026-12. Với tháng khác, nói “Tạo thư mục công lương và BHXH tháng 01/2027 giúp tôi”.
2. Đặt file công và file lương đang dùng vào đúng thư mục. Giữ nguyên tên, số lượng, sheet và công thức. Nếu một file chứa cả hai, giữ một bản trong 02_Tinh_luong và chỉ rõ sheet được phép đọc. Đừng chia sẻ cả thư mục tháng cho nơi chỉ được xem công.
3. Nói “Xem file công lương tháng 12/2026 giúp tôi. Giải thích mỗi sheet dùng làm gì và hỏi những chỗ chưa rõ. Chưa sửa hoặc tính gì cả”.
4. Khi đã xác nhận, bạn có thể nói “Ghi nhớ cách đọc file cho các tháng sau”. Trợ lý lưu quy ước không chứa giá trị cá nhân tại `03_Cong_Luong/Quy_uoc.md` khi được phép. Tháng sau, trợ lý kiểm tra lại nếu cột, đơn vị, quy tắc hoặc thời gian áp dụng thay đổi.

## Cấu trúc thực tế

```text
c&b-work/
├── 01_Phap_luat/
│   ├── Lao_dong/
│   ├── BHXH/
│   └── Thue_TNCN/
├── 02_BHXH/
│   └── 2026-12/
├── 03_Cong_Luong/
│   └── 2026-12/
│       ├── 01_Cham_cong/
│       └── 02_Tinh_luong/
└── 04_Tro_ly/
```

Các thư mục nghiệp vụ ban đầu trống. Đặt sổ BHXH dùng xuyên tháng ngay trong `02_BHXH` nếu có. Theo dõi hồ sơ đang mở bằng cùng mã cho đến khi có kết quả. Thư mục `01_Phap_luat/BHXH` dành cho văn bản quy định, còn `02_BHXH` dành cho hồ sơ nghiệp vụ.

## Xem tài liệu

Trong [Tài liệu](Bat_dau.html#tai-lieu), chọn **Pháp luật** để tìm theo tên hoặc số văn bản. **Mở PDF** dùng bản lưu trong `01_Phap_luat` trên máy. Các PDF pháp luật đi kèm khi tải dự án từ GitHub. Bạn có thể chọn **Nguồn Chính phủ** để đối chiếu bản gốc trực tuyến.

Để xem danh sách thực tế sau khi thêm tài liệu, bấm **Chọn thư mục** và chọn `01_Phap_luat` hoặc thư mục nghiệp vụ được phép xem. Trình duyệt có thể yêu cầu xác nhận cho cả thư mục con. Trang xử lý danh sách tại máy và không tải tệp lên mạng.

- Tìm theo tên hoặc đường dẫn, có thể gõ tiếng Việt không dấu. Lọc theo loại tệp, thư mục con hoặc đúng tên tháng như `2026-12`.
- Chọn **Trên máy** để xem toàn bộ tệp đã chọn. Tệp ẩn và tệp tạm của Excel được bỏ qua. Tên, đường dẫn tương đối, dung lượng và ngày sửa giúp phân biệt các bản cùng tên.
- Dùng **Làm mới** sau khi thêm tệp. Một số trình duyệt cần chọn lại thư mục. **Bỏ chọn** hoặc tải lại trang để xóa danh sách khỏi phiên hiện tại. Tệp gốc vẫn ở nguyên trên máy.

## Danh sách trợ lý

Mở [mục Trợ lý](Bat_dau.html#tro-ly) để xem nhiệm vụ, quy tắc và sao chép câu lệnh. Trong [04_Tro_ly](04_Tro_ly/), mỗi trợ lý có một thư mục riêng cùng cấp. Quản lý và điều phối là hai skill của phiên chính. Các trợ lý nghiệp vụ có cấu hình agent riêng. Bạn có thể giao việc bằng lời trong cùng cuộc trò chuyện.

<!-- cb:tro-ly -->
| Trợ lý | Trạng thái | Câu lệnh ví dụ |
|---|---|---|
| [Quản lý trợ lý](04_Tro_ly/cb-quan-ly-agent/README.md) | Đang dùng | Cho tôi xem các trợ lý đang có và những nhiệm vụ có thể bị trùng. |
| [Điều phối](04_Tro_ly/cb-dieu-phoi/README.md) | Đang dùng | Tạo thư mục công lương và BHXH tháng 12/2026 giúp tôi, giữ nguyên các file đã có. |
| [Tra cứu pháp luật](04_Tro_ly/cb-phap-ly/README.md) | Đang dùng | Tra quy định về đóng BHXH khi nghỉ không lương trong tháng 12/2026. Hãy hỏi tôi ngày phát sinh và dữ kiện còn thiếu trước khi kết luận. |
| [Kiểm tra Excel](04_Tro_ly/cb-excel/README.md) | Đang dùng | Xem các file chấm công tháng 12/2026. Giải thích từng sheet, tìm cột sai kiểu và công thức bất thường. Chỉ báo cáo. |
| [Chấm công](04_Tro_ly/cb-cham-cong/README.md) | Đang dùng | Tìm ca thiếu lượt ra, nghỉ trùng công và giờ tăng ca chưa được duyệt trong tháng 12/2026. |
| [Bảo hiểm xã hội](04_Tro_ly/cb-bhxh/README.md) | Đang dùng | Rà hồ sơ BHXH còn mở đến tháng 12/2026, nêu hồ sơ cần bổ sung và việc ảnh hưởng đến lương. |
| [Tính lương](04_Tro_ly/cb-tinh-luong/README.md) | Đang dùng | Rà đầu vào kỳ 12/2026. Chỉ lập bản lương nháp mới cho phần đủ căn cứ và báo rõ phần còn thiếu. |
| [Đối soát lương](04_Tro_ly/cb-doi-soat/README.md) | Đang dùng | Đối soát lương tháng 12/2026 với nguồn đã duyệt và kỳ trước nếu có. Báo chênh lệch từng mã, kể cả các lỗi bù trừ. |
<!-- /cb:tro-ly -->

### Cách các trợ lý phối hợp

Excel xác định cách đọc từng bảng một lần cho mỗi phiên bản và phạm vi được phép. Trong cùng cuộc trò chuyện, Điều phối chuyển cho mỗi bước phần mô tả cột cần dùng. Mỗi trợ lý vẫn đọc dữ liệu gốc cần thiết cho việc của mình. Nếu bạn sửa số liệu nhưng giữ nguyên cột, trợ lý kiểm tra lại dữ liệu và các kết quả bị ảnh hưởng.

| Bước | Kết quả bạn nhận được |
|---|---|
| Kiểm tra Excel | Danh sách nguồn, cách đọc cột, đơn vị và lỗi kỹ thuật. |
| Chấm công | Tổng công, phép, tăng ca và những ca cần xác minh. |
| BHXH và Pháp luật | BHXH rà hồ sơ, dùng ngày nghỉ đã xác nhận nếu cần và trình khoản ảnh hưởng lương. Pháp luật giải thích căn cứ đúng thời điểm. |
| Bạn xác nhận | Duyệt công, xác nhận cách xử lý BHXH, khoản phát sinh và quy tắc áp dụng. |
| Tính lương | Bảng lương nháp theo đúng phiên bản đầu vào đã xác nhận. |
| Đối soát | Báo cáo chênh lệch theo từng người và khoản, kiểm lại từ nguồn đã duyệt. Người kiểm tra độc lập rà soát trước khi duyệt chi. |

Bạn có thể nói “Rà công và BHXH tháng 12/2026. Dùng chung cách đọc Excel, gộp lỗi trùng và cho tôi biết việc nào cần xác nhận trước khi tính lương. Chỉ báo cáo.”

### Quản lý bằng tiếng Việt

- “Tôi muốn thêm trợ lý thuế TNCN để tra cứu văn bản trong 01_Phap_luat/Thue_TNCN. Kiểm tra xem việc này đã có trợ lý phụ trách chưa.”
- “Bổ sung quy tắc kiểm tra công thức bị thay bằng số cho trợ lý Excel.”
- “Tạm ngưng trợ lý BHXH.” Khi cần dùng tiếp, nói “Bật lại trợ lý BHXH.”
- “Cho tôi xem lịch sử sửa trợ lý Excel” hoặc “Khôi phục bản trước lần sửa gần nhất.”

Khi bạn xác nhận xóa một trợ lý nghiệp vụ, công cụ chuyển cấu hình vào kho và gỡ khỏi danh sách đang dùng. Có thể yêu cầu khôi phục bằng tên. Tạm ngưng vẫn giữ hướng dẫn trong 04_Tro_ly. Lịch sử sửa được lưu trong `.lich_su_tro_ly` và có thể được đưa lên GitHub cùng các cấu hình trợ lý. Đừng ghi thông tin cá nhân vào lịch sử hoặc hướng dẫn.

Sau khi thay đổi cấu hình, tải lại trang hướng dẫn. Mở phiên Codex mới nếu danh sách chưa được nạp lại.

## Nhịp làm việc

| Khi nào | Bạn có thể nói |
|---|---|
| Hằng ngày | Rà các hồ sơ BHXH tháng này và hồ sơ còn mở từ tháng trước. |
| Có thay đổi | Tra quy định trong kho pháp luật và dẫn căn cứ đúng ngày phát sinh. |
| Đầu tháng | Tạo thư mục công lương tháng 01/2027, giữ nguyên dữ liệu đã có. |
| Khi nhận bảng | Kiểm tra file công của tháng, báo cột lạ, ca trùng và giờ còn thiếu. |
| Cuối kỳ công | Tổng hợp công và tách giờ làm thêm chưa duyệt. |
| Sau duyệt công | Dùng công đã duyệt, khoản phát sinh, BHXH và quy tắc đã xác nhận để lập bản lương nháp mới. |
| Trước duyệt chi | Đối soát từng mã và khoản với nguồn, so với tháng trước nếu có. |

Không dùng tiền lương thật trước khi xác minh quyền xử lý và thử đối chiếu với kỳ đã được công ty duyệt. Lương nháp, đối soát và điều chỉnh để riêng từng phiên bản trong 02_Tinh_luong. Quyền đọc chỉ do hệ thống công ty thiết lập. Người được phân quyền quyết định phê duyệt, gửi phiếu, nộp bảo hiểm và chuyển tiền.

## Khi cần xem thêm

Chọn **Sổ tay**, **Quy tắc công ty** hoặc **Phiếu kỳ tùy chọn** ở cuối trang để xem ngay trong khung đọc. Bấm **Đóng** hoặc phím **Esc** để quay lại. Trang hoạt động cả khi không có mạng.

- Các biểu mẫu đều tùy chọn. Xem [mẫu cột Excel](.huong_dan/Mau_cot.md), [quy tắc công ty](.huong_dan/Mau_thiet_lap.md) và [phiếu kỳ](.huong_dan/Phieu_ky.md).
- Cách chọn trợ lý có trong [hướng dẫn chung](AGENTS.md). [Quản lý trợ lý](.agents/skills/cb-quan-ly-agent/SKILL.md) cập nhật các hồ sơ trong 04_Tro_ly, bảng điều phối và giao diện từ cùng danh mục. Các cấu hình ở `.codex/agents` và các skill ở `.agents/skills`.
- Tab Tài liệu chỉ liệt kê thông tin tệp trong thư mục bạn chọn. Khi muốn phân tích file hoặc tạo thư mục, hãy gửi yêu cầu trong Codex.
