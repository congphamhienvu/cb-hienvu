# Trợ lý C&B · Bắt đầu với ba thư mục

**Mở [Bat_dau.html](Bat_dau.html)** để chọn tháng, xem sơ đồ và lấy câu lệnh. Mở dự án `c&b-work` trong Codex để dùng các skill. Bạn có thể nói chuyện bình thường với trợ lý.

## Lần đầu

1. Dùng [bài thử dữ liệu giả](.huong_dan/Thu_bang_du_lieu_gia.md) hoặc bản đã ẩn danh được công ty cho phép. Đã có sẵn tháng 2026-12. Với tháng khác, nói “Tạo thư mục công lương và BHXH tháng 01/2027 giúp tôi”.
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
└── 03_Cong_Luong/
    └── 2026-12/
        ├── 01_Cham_cong/
        └── 02_Tinh_luong/
```

Các thư mục nghiệp vụ ban đầu trống. Đặt sổ BHXH dùng xuyên tháng ngay trong `02_BHXH` nếu có. Theo dõi hồ sơ đang mở bằng cùng mã cho đến khi có kết quả. Thư mục `01_Phap_luat/BHXH` dành cho văn bản quy định, còn `02_BHXH` dành cho hồ sơ nghiệp vụ.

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

- Các biểu mẫu đều tùy chọn. Xem [mẫu cột Excel](.huong_dan/Mau_cot.md), [quy tắc công ty](.huong_dan/Mau_thiet_lap.md) và [phiếu kỳ](.huong_dan/Phieu_ky.md).
- Trợ lý dùng [hướng dẫn chung](AGENTS.md), [điều phối](.agents/skills/cb-dieu-phoi/SKILL.md) và sáu chuyên môn. Các cấu hình ở `.codex/agents`. Các skill ở `.agents/skills`. Nếu giao diện chưa nạp thay đổi, mở lại c&b-work trong phiên mới hoặc yêu cầu Codex đọc AGENTS.md.
- Trang HTML chỉ giúp xem hướng dẫn và sao chép câu lệnh. Trang không đọc file, tạo thư mục hay tự nộp hồ sơ. Hãy dán câu lệnh vào Codex để thực hiện.
