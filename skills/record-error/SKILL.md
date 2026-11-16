---
name: record-error
description: Ghi lỗi đã sửa và đã xác minh vào .devloopflow/errors/ (file chi tiết + dòng INDEX) để các lần sau không lặp lại; kiểm lỗi đã từng xảy ra trước khi fix. Dùng rời sau khi sửa một lỗi; cũng được /devloopflow:run gọi sau mỗi finding. Record fixed bugs so they are not repeated.
argument-hint: "<finding hoặc mô tả lỗi đã sửa>"
---

# record-error

Input: `$ARGUMENTS`.

Bước 0: đọc `../conventions/SKILL.md` (mục ".devloopflow/errors/ được đọc ở 6 thời điểm" và cách đọc) và `.devloopflow/devloopflow.md` (nếu có). Template: `templates/error.md` (cạnh file này).

## Trước khi fix lỗi do reviewer/kiểm AC tìm ra (bước 8, 9 của run)
- Đọc `.devloopflow/errors/INDEX.md`, kiểm lỗi này đã từng xảy ra chưa.
- Đã có file lỗi: đọc cách fix cũ, áp dụng, cập nhật file đó (occurrences +1, thêm task id). Cùng nguyên nhân gốc lần 2 trong cùng task → dừng và báo user ("lần 2" = lỗi đã được xác nhận sửa đúng và ghi errors/ rồi xuất hiện lại; finding chưa sửa đúng ở lần kiểm lại thì đi tiếp vòng sửa sau, không tính).
- Chưa có: fix xong, test xanh mới tạo file mới.

## Giữ INDEX gọn (`.devloopflow/errors/INDEX.md`)
- Mỗi lỗi vẫn đúng một dòng `[tag] tóm tắt → <file>`; chi tiết luôn nằm trong file riêng của lỗi, không đưa vào INDEX.
- INDEX vượt khoảng 100 dòng thì gom các dòng thành nhóm theo tag chính, mỗi nhóm một tiêu đề `## <tag>` (module hoặc loại việc), dòng trong nhóm giữ nguyên. Việc gom chỉ đổi chỗ đặt dòng, không đổi chữ, không xoá dòng. Người đọc (agent chính, `planner`, `tdd`, `code-reviewer`, `ac-verifier`) chỉ đọc nhóm có tag khớp module hoặc loại việc đang làm cộng nhóm `chung`, rồi mở file chi tiết của dòng liên quan; không cần đọc hết INDEX.
- Lỗi đã hết hiệu lực (code đã bị xoá hẳn, module không còn): chuyển file sang `.devloopflow/errors/archive/` và chuyển dòng sang cuối INDEX dưới tiêu đề `## archive`; không xoá nội dung.

## Ghi lỗi (.devloopflow/errors/)
- Sau khi fix và test xanh: tạo `.devloopflow/errors/YYYYMMDD-<slug>.md` theo `templates/error.md`, thêm 1 dòng vào `.devloopflow/errors/INDEX.md`.
- Lỗi đã có file thì cập nhật (occurrences +1, thêm task id), không tạo mới.
- PHẢI ghi cho MỌI finding đã sửa: finding của code-reviewer và ac-verifier, mọi mức đã được sửa (finding Low/Very Low nằm trong backlog, chưa sửa thì chưa ghi; ghi khi được sửa bằng `fix-backlog`). Không tự cho một finding là "không phải lỗi" để bỏ qua.
- Chỉ được KHÔNG ghi khi finding chưa xác minh được nguyên nhân gốc (ví dụ test lỗi môi trường chưa chứng minh được nguyên nhân). Khi đó ghi lý do vào task ("Chưa ghi .devloopflow/errors/: <lý do>"), không ghi suy đoán.
- Ghi đầy đủ mọi mục: triệu chứng (kèm thông báo lỗi/output thật), nguyên nhân gốc, cách fix (path file + tên test tái hiện), quy tắc phòng tránh, dấu hiệu nhận biết khi review. Chỉ ghi điều đã xảy ra và đã xác minh, không suy đoán nguyên nhân.

## Dùng rời
Lỗi do user báo hoặc tự tìm thấy (không qua code-reviewer/ac-verifier): `found_by` ghi `user`, các quy tắc còn lại giữ nguyên (đã fix, test xanh, đã xác minh nguyên nhân gốc).
