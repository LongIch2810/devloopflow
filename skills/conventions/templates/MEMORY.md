# MEMORY: bản đồ kinh nghiệm của dự án này
<!-- File này là BẢN ĐỒ cho AGENT đọc, không phải nơi chứa chi tiết. Mỗi bài học là MỘT file `.devloopflow/memory/M-<n>.md` (mẫu memory-item.md); ở đây mỗi bài học chỉ có MỘT dòng trỏ tới file đó, gom theo vùng (module hoặc loại việc). Lịch sử thêm/sửa nằm ở `.devloopflow/memory/LOG.md` (mẫu memory-log.md), mục `hết hiệu lực` chuyển sang `.devloopflow/memory/archive/` và bị bỏ khỏi bản đồ. Do skill reflect và remember ghi. Chỉ ghi điều có bằng chứng (task id, path:dòng, id finding, hoặc lời user nguyên văn). Không secret, token, mật khẩu, PII. Không xoá file bài học; chỉ thêm, cập nhật, hoặc chuyển sang archive. Lỗi đã sửa có nguyên nhân gốc ở `.devloopflow/errors/` thì dẫn link, không chép lại. -->

- Cập nhật lần cuối: <YYYY-MM-DD>
- Id `M-<n>` tăng dần trong toàn dự án, không dùng lại. Id mới = số lớn nhất trong `memory/` và `memory/archive/` + 1.
- Giới hạn: bản đồ này tối đa khoảng 60 dòng, mỗi vùng tối đa 10 dòng (xem "Giữ bản đồ ngắn" trong `conventions/SKILL.md`).

## Cách đọc (dành cho agent)
1. Đọc "Điểm vào dự án" và TÊN các vùng. Chọn vùng khớp module, loại việc hoặc từ khóa của việc đang làm, cộng vùng `Chung`. Không đọc vùng không liên quan.
2. Trong vùng đã chọn, chọn dòng có "Khi nào áp dụng" đúng với việc đang làm. Không chắc khớp thì chọn (đọc nhầm một mục rẻ hơn bỏ sót).
3. Chỉ mở `memory/M-<n>.md` của dòng đã chọn khi cần bằng chứng hoặc lý do. Áp dụng "Quy tắc" ngay ở dòng bản đồ; khi áp dụng thì dẫn id `M-<n>` trong plan, test, finding hoặc report. KHÔNG mở cả thư mục `memory/` và không đọc `memory/archive/` hay `memory/LOG.md` trừ khi user yêu cầu.
4. Theo `loại` (cột Loại): `Hay quên` là danh sách kiểm bắt buộc (reviewer và ac-verifier kiểm, planner và tdd phủ); `Ý của user` coi như yêu cầu của user, trái nó thì hỏi user; `Đã học được` là sự thật về dự án (nguồn "user nói" thì kiểm lại bằng code khi dùng cho quyết định lớn); `Quy trình` điều chỉnh cách làm.
5. Mâu thuẫn với tài liệu dự án hoặc code: tài liệu và code thắng (mục có thể đã cũ), báo user. Mâu thuẫn với lời user trong phiên hiện tại: lời user thắng.

## Điểm vào dự án
<!-- Chỉ trỏ tới nơi đã có, không chép nội dung. Giữ đúng các dòng sau; thêm dòng cho tài liệu chính của dự án khi biết. -->
- Cấu hình quy trình (lệnh test, lint, build, chạy app; cách kiểm AC, cách viết test, chỗ rủi ro): `.devloopflow/devloopflow.md`
- Lỗi đã sửa và quy tắc phòng tránh: `.devloopflow/errors/INDEX.md`
- Lỗi nhẹ chờ xử lý: `.devloopflow/review/backlog.md` (đã chuyển sang thư mục thì `backlog/INDEX.md`)
- Spec, plan, task đang làm: `.devloopflow/specs/`, `.devloopflow/plans/active/`, `.devloopflow/tasks/active/`

## Vùng: Chung
<!-- Mỗi vùng một tiêu đề `## Vùng: <tên module hoặc loại việc>` và một bảng như dưới. Bài học áp dụng nhiều vùng thì đặt ở vùng đầu tiên liên quan, hoặc ở `Chung` nếu áp dụng gần như mọi việc; không lặp lại ở hai vùng. Loại: Hay quên | Đã học được | Ý của user | Quy trình. Ví dụ dòng: | M-1 | Hay quên | khi sửa schema DB | Viết migration và đường lùi trước khi sửa model | 2 | memory/M-1.md | -->
| Id | Loại | Khi nào áp dụng | Quy tắc (một câu mệnh lệnh) | Số lần | Chi tiết |
|---|---|---|---|---|---|
