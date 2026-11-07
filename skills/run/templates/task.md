---
id: YYYYMMDD-<slug>
spec: .devloopflow/specs/<id>.md   # bỏ trống kèm "Bỏ qua spec: <lý do>" nếu user bỏ qua
plan: .devloopflow/approved/<id>.md
status: planning   # planning | in_progress | blocked | completed
owner:
started_at: YYYY-MM-DD
completed_at:
---

> Ghi đầy đủ, không tóm tắt, không cắt bớt, không bịa. Thiếu nguồn thì ghi CHƯA CÓ NGUỒN và hỏi user.

# Task <id>

## Trạng thái
- Bước hiện tại (số bước trong flow):
- Đã xong:
- Đang làm:
- Sắp làm:

## File đã thay đổi
| Path | Thay đổi gì | Sub-task |
|------|-------------|----------|

## Đã đọc errors
- ST-1: <danh sách file .devloopflow/errors/> (hoặc "Đã đọc INDEX, không có lỗi liên quan")

## Lịch sử audit plan (chỉ thêm, không xoá)
- Lần <n> (mỗi plan mới hoặc plan cập nhật giữa chừng có đúng 1 lần) — ngày: — kết luận: — report: `.devloopflow/plans/audits/<id>.audit-<n>.md`
  - Finding (nguyên văn): ...
  - Planner đã sửa thế nào:
  - Agent chính xác nhận (đã sửa đúng / chưa):

## Lịch sử review (chỉ thêm, không xoá)
- Vòng <n> — ngày: — kết luận:
  - R<n>-<k> → finding (nguyên văn): ...
    - Test tái hiện (tên test + file):
    - File đã sửa:
    - File .devloopflow/errors/ đã ghi/cập nhật:
  - Vòng sửa <k>/5 (sau vòng <n>) — model của `tdd`: <tên model> — leo thang (vòng sửa 4-5): có/không — dấu hiệu thiết kế sai (từ report): có/không — report sửa của `tdd` (nguyên văn): ...

## Lịch sử kiểm AC (chỉ thêm, không xoá)
- Sổ FAIL (để làm việc sau): `.devloopflow/verify/<id>/fails.md`
- Lần <n> (1 = toàn bộ AC; ≥ 2 = chạy lại verify-ac riêng do user gọi, mặc định các mục `mở` trong `fails.md`) — ngày: — kết luận: — report: `.devloopflow/verify/<id>/report-<n>.md`
  - V<n>-<k> → FAIL (nguyên văn): ...
    - Ai sửa (user | `tdd` theo yêu cầu user) + test tái hiện (tên test + file):
    - File đã sửa:
    - File .devloopflow/errors/ đã ghi/cập nhật:
  - Kết quả mới nhất của từng AC (điều kiện đóng task: tất cả PASS): AC-1 PASS | AC-2 FAIL | ...

## Finding hoãn (Low, Very Low) — quyết ở bước 10 (chỉ thêm, không xoá)
- R<n>-<k> [Low|Very Low] <file>:<dòng> — finding (nguyên văn): ... — vòng review: <n> — trạng thái: chờ quyết | đã sửa (`.devloopflow/errors/<file>`) | đã đưa vào backlog B-<n> (<ngày>) | bỏ vì finding sai theo user (<ngày>, lý do)

## Blocked
- Lý do: Không có
- Lỗi còn lại: Không có
- Đề xuất: Không có
