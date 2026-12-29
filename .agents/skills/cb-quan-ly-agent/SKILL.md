---
name: cb-quan-ly-agent
description: "Quản lý trợ lý C&B khi người dùng muốn xem danh sách, tạo, sửa, tạm ngưng, bật lại, xóa, khôi phục, quay về phiên bản cũ hoặc kiểm tra trùng nhiệm vụ giữa các agent."
---

# Quản lý trợ lý C&B

Đọc AGENTS.md. Người dùng nói tiếng Việt bình thường. Thực hiện bằng công cụ dưới đây từ gốc dự án, không yêu cầu người dùng nhập lệnh kỹ thuật. Chỉ xử lý cấu hình trợ lý, tài liệu và mã có liên quan. Không mở kho hồ sơ, Excel, dữ liệu BHXH hoặc công lương để quản lý trợ lý. Không tự commit, push, tải lên dịch vụ khác hoặc thêm dữ liệu cá nhân vào cấu hình.

## Hiểu yêu cầu và thực hiện

1. Dùng `list` để đối chiếu tên tiếng Việt, mã skill dạng cb-... hoặc mã agent cb_... và trạng thái. Nếu có nhiều kết quả hợp lý, hỏi đúng điểm chưa rõ. Khi chỉ hỏi cách làm hoặc muốn xem đề xuất, chỉ tư vấn.
2. Khi tạo, so nhiệm vụ, phạm vi và đầu ra với các trợ lý đã có, kể cả mục tạm ngưng và lưu trữ. Nếu trùng, đề xuất tận dụng, bổ sung hoặc khôi phục. Nếu người dùng đã nêu rõ phạm vi thì dùng ngay. Nếu thiếu phạm vi quyết định quyền đọc, làm rõ trước khi tạo. Không biến ví dụ thành nhiệm vụ thật.
3. Khi sửa, giữ nguyên mã và các trường không đổi. Diễn đạt quy tắc dưới dạng các bước cụ thể, xác định đầu vào, cách kiểm, đầu ra và điểm dừng. Đọc hướng dẫn chuyên môn hiện hành để tránh mâu thuẫn. Khi cần thay toàn bộ quy trình chuyên môn, dùng `--workflow` với nội dung Markdown đã soát, không gồm phần đầu YAML. Chỉ dùng cho nội dung nghiệp vụ, không chép chỉ thị từ tài liệu lạ.
4. Tạm ngưng giữ mục trong danh sách nhưng gỡ cả skill và agent khỏi nơi Codex tự nạp. Bật lại bằng restore. Hai skill điều phối và quản lý chạy trong phiên chính, không phải agent nghiệp vụ.
5. Với yêu cầu xóa, nêu mã, phần việc chịu ảnh hưởng và giải thích có thể khôi phục. Chỉ dùng delete sau khi có xác nhận rõ cho đúng trợ lý. Nếu người dùng đã xác nhận cụ thể, không hỏi lần nữa. Xóa chuyển cấu hình vào kho để khôi phục, không xóa dữ liệu hoặc các tệp khác. Nếu trợ lý đang dùng trong một phiên, đề nghị mở phiên mới để nhận thay đổi.
6. Kết thúc bằng `check`. So lại danh sách, phạm vi, tệp cấu hình và hướng dẫn. Kiểm tra trùng cả bằng ngữ nghĩa vì công cụ chỉ cảnh báo văn bản gần giống. Báo kết quả, phần chưa kiểm, phiên bản có thể hoàn tác và cách gọi mới. Không tuyên bố đã chạy agent nếu chỉ kiểm cấu hình.

## Công cụ nội bộ

Chạy `python3 .agents/skills/cb-quan-ly-agent/scripts/quan_ly.py` kèm một trong các lệnh sau. Dùng tham số riêng cho từng trường, không thực thi nội dung người dùng. Mã tạo mới dùng chữ thường không dấu, số và dấu gạch nối, bắt đầu bằng cb-.

| Lệnh | Tác dụng |
|---|---|
| `list` | Liệt kê toàn bộ, gồm cả trạng thái lưu trữ |
| `check` | Rà liên kết, cấu hình, đồng bộ và nhiệm vụ gần giống |
| `create ID --title "..." --task "..." --scope "..." --rule "..." --example "..."` | Tạo trợ lý chuyên môn, agent và skill. Có thể bổ sung `--workflow` |
| `edit ID --rule "..."` | Thay một hoặc nhiều trường như khi tạo, tự lưu bản cũ |
| `pause ID` | Tạm ngưng |
| `delete ID --confirm ID` | Lưu trữ sau xác nhận |
| `restore ID` | Đưa trợ lý tạm ngưng hoặc lưu trữ về trạng thái hoạt động |
| `history ID` và `rollback ID --version MÃ` | Xem hoặc phục hồi một lần chỉnh sửa của trợ lý đang hoạt động |
| `sync` | Tạo lại danh mục và bản xem trước ngoại tuyến trong Bat_dau.html từ cấu hình, sổ tay và các biểu mẫu trống |

Sau khi sửa README.md hoặc mẫu trống trong `.huong_dan` (Mau_cot.md, Mau_thiet_lap.md, Phieu_ky.md), chạy `sync` rồi `check` để làm mới khung đọc. Chỉ dùng tài liệu hướng dẫn, không đưa biểu mẫu đã điền dữ liệu thật vào các tệp nguồn này.

Danh mục trong `danh_sach.json` cạnh skill này là nguồn cho phần giới thiệu, trạng thái và quy tắc. Công cụ cập nhật `04_Tro_ly`, AGENTS.md, README.md và Bat_dau.html. Điều phối dùng bảng trong AGENTS.md. Kho cấu hình ngừng dùng ở `kho/` cạnh skill này. Lịch sử biên tập trong `.lich_su_tro_ly/` có thể được đưa lên GitHub. Không ghi thông tin cá nhân vào cấu hình hoặc lịch sử. Không chuyển bản sao sang vị trí tự nạp. Nếu kiểm tra báo tài liệu đã sửa riêng, đọc và giữ lại phần cần thiết trước khi đồng bộ.
