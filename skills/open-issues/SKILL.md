---
name: open-issues
description: Liệt kê và đếm các lỗi tồn đọng chưa giải quyết được ghi trong các sổ của devloopflow - backlog lỗi nhẹ (.devloopflow/review/backlog.md, `chờ xử lý`), sổ FAIL của kiểm AC (.devloopflow/verify/<id>/fails.md, `mở`), finding hoãn của task đang dở (`chờ quyết`) và finding High/Medium còn mở trong review. Chỉ đọc, không sửa file, không giao subagent. Dùng để biết còn bao nhiêu lỗi tồn đọng và nằm ở sổ nào. List and count unresolved issues recorded in devloopflow ledgers.
argument-hint: "[backlog | verify | hoãn | review | <id task>]  (bỏ trống: mọi sổ)"
---

# open-issues

Input: `$ARGUMENTS`: bỏ trống (mọi sổ), hoặc một trong `backlog`, `verify`, `hoãn`, `review`, hoặc `<id task>` (chỉ các lỗi của task đó).

Skill này CHỈ ĐỌC: không sửa, không tạo, không xoá file nào, không giao subagent, không đụng git. Chỉ báo điều đã đọc thấy trong file, không suy đoán; mục nào không đọc được thì ghi "Không đọc được", sổ không tồn tại thì ghi "Chưa có sổ". Lỗi đã sửa (`.devloopflow/errors/`) KHÔNG tính là tồn đọng.

## Bốn sổ được đọc
| Nhóm | File | Tính là tồn đọng khi | Xử lý bằng |
|---|---|---|---|
| backlog | `.devloopflow/review/backlog.md`, bảng "Tổng hợp" | Trạng thái `chờ xử lý` | `/devloopflow:fix-backlog` |
| verify | `.devloopflow/verify/*/fails.md`, bảng "Tổng hợp" của từng task | Trạng thái `mở` (không tính `đã PASS` và `huỷ do đổi plan/spec`) | `/devloopflow:fix-verify <id>` rồi `/devloopflow:verify-ac <id> lại` |
| hoãn | `.devloopflow/tasks/active/*.md`, mục "Finding hoãn (Low, Very Low)" | Trạng thái `chờ quyết` | `/devloopflow:resume <id>` (quyết ở bước 10) |
| review | `.devloopflow/tasks/active/*.md`, mục "Lịch sử review" | Finding High/Medium của vòng review gần nhất chưa được ghi là đã sửa đúng | `/devloopflow:resume <id>` |

Nhóm `review` suy ra từ lịch sử trong task file nên kém chắc chắn hơn ba nhóm có trạng thái ghi sẵn: ghi rõ trong kết quả là "suy ra từ Lịch sử review" và dẫn id finding. Không rõ thì ghi "Không xác định được".

## Cách làm
1. Chọn nhóm theo `$ARGUMENTS`. Có `<id task>` thì chỉ đọc `verify/<id>/fails.md` và task `<id>` trong `tasks/active/` (và mục backlog có "Task nguồn" là id đó).
2. Đọc từng sổ trong nhóm, đếm đúng theo cột "Tính là tồn đọng khi". Không đoán trạng thái từ chữ ngoài cột trạng thái.
3. In kết quả theo mẫu dưới.

## Mẫu kết quả
```
Lỗi tồn đọng: <tổng> (backlog <a> · verify <b> · hoãn <c> · review <d>)

backlog (<a>) — .devloopflow/review/backlog.md
- B-<n> [Low|Very Low] <file>:<dòng> — <tóm tắt> (task nguồn <id>, ngày ghi <ngày>)

verify (<b>)
- <id task> / V<lần>-<k> [<loại>] AC-<n> — <tóm tắt> (phát hiện ở lần <n>)

hoãn (<c>)
- <id task> / R<vòng>-<k> [Low|Very Low] <file>:<dòng> — <tóm tắt> (vòng review <n>)

review (<d>)
- <id task> / R<vòng>-<k> [High|Medium] <file>:<dòng> — <tóm tắt> (suy ra từ Lịch sử review, vòng sửa <k>/5)

Làm tiếp: <lệnh cụ thể cho nhóm có nhiều nhất, hoặc "Không có lỗi tồn đọng">
```
- Nhóm có 0 mục: ghi `(0)` và bỏ liệt kê. Sổ chưa tồn tại: ghi "Chưa có sổ" thay cho số.
- Tóm tắt lấy nguyên văn một dòng từ sổ, không viết lại. Danh sách dài hơn 20 mục trong một nhóm: in 20 mục đầu và ghi "còn <n> mục nữa, xem <path>".

## Bất biến
- Chỉ đọc. Không tự sửa lỗi, không đổi trạng thái, không gọi `fix-backlog` hay `fix-verify` thay user.
- Không tính hai lần: một lỗi chỉ nằm ở một nhóm. Finding hoãn đã chuyển sang backlog thì tính ở backlog, không tính ở hoãn.
- Không bịa số liệu; số đếm phải khớp danh sách in ra.
- Không đụng git.
