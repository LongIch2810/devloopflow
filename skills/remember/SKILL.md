---
name: remember
description: Ghi nhanh một điều user muốn plugin nhớ vào .devloopflow/MEMORY.md, không cần task - lệnh ngắn `/devloopflow:remember <điều cần nhớ>`. Lời user được lưu nguyên văn, kèm loại, tag, "khi nào áp dụng" và quy tắc một câu để các agent sau đọc và áp dụng. Dùng bất kỳ lúc nào, khi muốn dặn plugin một điều; sau task thì dùng reflect. Quickly record something the user wants the plugin to remember.
argument-hint: "<điều cần nhớ>  (có thể bắt đầu bằng id task để gắn với task đó)"
---

# remember

Input: `$ARGUMENTS`: điều user muốn plugin nhớ. Từ đầu tiên đúng dạng id (`YYYYMMDD-<slug>`) và có file trong `.devloopflow/tasks/` thì là id task gắn kèm, phần còn lại là điều cần nhớ; không có id thì "không gắn task". Bỏ trống: hỏi user MỘT câu "Bạn muốn plugin nhớ điều gì?" rồi dừng chờ.

Ví dụ:
```
/devloopflow:remember luôn hỏi tôi trước khi đổi schema DB
/devloopflow:remember test của module billing phải mock cổng thanh toán, không gọi thật
/devloopflow:remember 20260315-dang-nhap-email đừng quên kiểm token hết hạn
```

Bước 0: đọc `../conventions/SKILL.md` (mục "MEMORY.md") và bản đồ `.devloopflow/MEMORY.md` (chưa có thì tạo từ `../conventions/templates/MEMORY.md`). Còn cấu trúc cũ thì chuyển theo "Chuyển bản cũ" trong `conventions` trước khi ghi.

## Các bước
1. **Giữ nguyên văn lời user** làm bằng chứng (trích trong ngoặc kép, kèm ngày). Không diễn đạt lại ý user.
2. **Điền các trường từ chính lời user:**
   - `loại`: cách user muốn làm hoặc muốn tránh → `Ý của user`; "đừng quên", "luôn kiểm" → `Hay quên`; sự thật về dự án → `Đã học được` (bằng chứng ghi "user nói"; kiểm được trong code thì thêm path:dòng); chuyện về cách quy trình hoạt động → `Quy trình`.
   - `tag`: module hoặc loại việc user nêu.
   - `khi nào áp dụng`: điều kiện kích hoạt user nêu.
   - `quy tắc`: một câu mệnh lệnh, kiểm được, lấy từ lời user.
   Trường nào lời user chưa nói rõ (thường là `khi nào áp dụng` hoặc `tag`) thì hỏi user MỘT câu gom mọi chỗ thiếu, rồi dừng chờ. Lời user đã đủ thì KHÔNG hỏi. Không tự điền cho đủ.
3. **Không phải điều cần nhớ:** nếu lời user là câu hỏi, hay không có quy tắc nào rút ra được, trả lời user và KHÔNG ghi gì.
4. **Gộp trùng:** so với các dòng trong bảng của vùng liên quan và vùng `Chung` ở bản đồ. Trùng ý với mục `có hiệu lực` thì CẬP NHẬT mục đó (số lần +1, "cập nhật gần nhất", thêm lời user mới vào "bằng chứng"), không thêm mục mới. Mâu thuẫn với mục cũ thì lời user mới thắng: mục cũ đổi sang `hết hiệu lực` kèm lý do "user nói lại <ngày>" và dẫn id mục mới; báo user mục cũ nào bị ảnh hưởng.
5. **Ghi:** MỘT file `.devloopflow/memory/M-<n>.md` (mẫu `../conventions/templates/memory-item.md`, đủ các trường, gồm `vùng`) và MỘT dòng trong bảng của vùng đó ở bản đồ `.devloopflow/MEMORY.md` (hai chỗ phải khớp nhau; vùng chưa có thì thêm `## Vùng: <tên>`; không rõ vùng thì `Chung`), một dòng ở `.devloopflow/memory/LOG.md` (tạo từ `../conventions/templates/memory-log.md` nếu chưa có; ghi "không gắn task" nếu không có id), đổi "Cập nhật lần cuối". Bản đồ vượt khoảng 60 dòng hoặc vùng vượt 10 dòng thì làm theo "Giữ bản đồ ngắn" trong `../conventions/SKILL.md`. Mục cũ bị lời user mới thay thế (hết hiệu lực) thì chuyển file sang `memory/archive/` và bỏ dòng khỏi bản đồ. Có id task thì thêm một dòng vào mục "Kinh nghiệm đã ghi" của task file đó.
6. **Báo user** một dòng: `M-<n>` (mới hay cập nhật), loại, tag, khi nào áp dụng, quy tắc. User bảo sửa hoặc bỏ thì sửa đúng ý đó (bỏ = đổi `hết hiệu lực`, không xoá).

## Bất biến
- Lời user lưu nguyên văn; không suy ra điều user chưa nói.
- Lời user chứa secret, token, mật khẩu hoặc PII: không ghi, báo user và đề nghị diễn đạt lại không có chúng.
- Chỉ ghi `.devloopflow/MEMORY.md`, `.devloopflow/memory/` (và task file nếu có id); không sửa code, test hay tài liệu dự án.
- Không đụng git.
