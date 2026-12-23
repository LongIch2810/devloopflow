# Backlog lỗi nhẹ (Low, Very Low) chờ xử lý
<!-- File này: .devloopflow/review/backlog/INDEX.md, chỉ có từ khi `backlog.md` bị chuyển sang thư mục vì phình quá ngưỡng (xem "Backlog lỗi nhẹ" trong `conventions/SKILL.md`). Là MỤC LỤC: mỗi mục `chờ xử lý` một dòng, chi tiết ở `.devloopflow/review/backlog/B-<n>.md` (mẫu backlog-item.md). Mục `đã sửa` hoặc `bỏ` được chuyển file sang `backlog/archive/` và bỏ dòng khỏi bảng này. Agent chính ghi cả hai NGAY khi code-reviewer báo finding Low/Very Low. Được commit nên không ghi secret. Xử lý các mục bằng /devloopflow:fix-backlog. -->

- Cập nhật lần cuối: <YYYY-MM-DD>
- Id `B-<n>` tăng dần trong toàn dự án, không dùng lại. Id mới = số lớn nhất trong `backlog/` và `backlog/archive/` + 1.
- Phạm vi: Hẹp | Vừa | Rộng (mức ảnh hưởng khi sửa, theo reviewer).
- Trạng thái trong bảng này chỉ có `chờ xử lý` hoặc `sửa một phần` (mục `đã sửa` và `bỏ` đã chuyển sang `archive/`). Ô PHẢI đúng một giá trị, không ghi thêm chữ. Cách đếm (BẮT BUỘC): tìm cột theo tiêu đề `Trạng thái` (không phải ô cuối — cột `Chi tiết` nằm sau), xét từng dòng dữ liệu bắt đầu bằng `| B-<n> |`; mọi dòng phải có ô `Trạng thái` là `chờ xử lý` hoặc `sửa một phần`, nên tồn đọng = tổng số dòng dữ liệu; dòng có giá trị khác thì liệt kê id thay vì đoán. Không đếm cụm chữ trong file.

| Id | Mức | Task nguồn | File:dòng | Tóm tắt (một dòng) | Phạm vi | Ngày ghi | Trạng thái | Chi tiết |
|---|---|---|---|---|---|---|---|---|
