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

Bước 0: đọc `../conventions/SKILL.md` (mục "MEMORY.md") và `.devloopflow/MEMORY.md` (chưa có thì tạo từ `../conventions/templates/MEMORY.md`).

## Các bước
1. **Giữ nguyên văn lời user** làm bằng chứng (trích trong ngoặc kép, kèm ngày). Không diễn đạt lại ý user.
2. **Điền các trường từ chính lời user:**
   - `loại`: cách user muốn làm hoặc muốn tránh → `Ý của user`; "đừng quên", "luôn kiểm" → `Hay quên`; sự thật về dự án → `Đã học được` (bằng chứng ghi "user nói"; kiểm được trong code thì thêm path:dòng); chuyện về cách quy trình hoạt động → `Quy trình`.
   - `tag`: module hoặc loại việc user nêu.
   - `khi nào áp dụng`: điều kiện kích hoạt user nêu.
   - `quy tắc`: một câu mệnh lệnh, kiểm được, lấy từ lời user.
   Trường nào lời user chưa nói rõ (thường là `khi nào áp dụng` hoặc `tag`) thì hỏi user MỘT câu gom mọi chỗ thiếu, rồi dừng chờ. Lời user đã đủ thì KHÔNG hỏi. Không tự điền cho đủ.
3. **Không phải điều cần nhớ:** nếu lời user là câu hỏi, hay không có quy tắc nào rút ra được, trả lời user và KHÔNG ghi gì.
4. **Gộp trùng:** so với bảng "Chỉ mục". Trùng ý với mục `có hiệu lực` thì CẬP NHẬT mục đó (số lần +1, "cập nhật gần nhất", thêm lời user mới vào "bằng chứng"), không thêm mục mới. Mâu thuẫn với mục cũ thì lời user mới thắng: mục cũ đổi sang `hết hiệu lực` kèm lý do "user nói lại <ngày>" và dẫn id mục mới; báo user mục cũ nào bị ảnh hưởng.
5. **Ghi** vào `.devloopflow/MEMORY.md`: MỘT dòng ở bảng "Chỉ mục" và MỘT khối `### M-<n>` ở "Chi tiết" (đúng các trường của mẫu; hai chỗ phải khớp nhau), một dòng ở "Lịch sử" (ghi "không gắn task" nếu không có id), đổi "Cập nhật lần cuối". Id `M-<n>` tăng dần, không dùng lại. Có id task thì thêm một dòng vào mục "Kinh nghiệm đã ghi" của task file đó.
6. **Báo user** một dòng: `M-<n>` (mới hay cập nhật), loại, tag, khi nào áp dụng, quy tắc. User bảo sửa hoặc bỏ thì sửa đúng ý đó (bỏ = đổi `hết hiệu lực`, không xoá).

## Bất biến
- Lời user lưu nguyên văn; không suy ra điều user chưa nói.
- Lời user chứa secret, token, mật khẩu hoặc PII: không ghi, báo user và đề nghị diễn đạt lại không có chúng.
- Chỉ ghi `.devloopflow/MEMORY.md` (và task file nếu có id); không sửa code, test hay tài liệu dự án.
- Không đụng git.
