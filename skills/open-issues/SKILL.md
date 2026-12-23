---
name: open-issues
description: Liệt kê và đếm các lỗi tồn đọng chưa giải quyết được ghi trong các sổ của devloopflow - backlog lỗi nhẹ (.devloopflow/review/backlog.md hoặc backlog/INDEX.md, `chờ xử lý`), sổ FAIL của kiểm AC (.devloopflow/verify/<id>/fails.md, `mở`) và finding Critical/High/Medium còn mở trong review. Chỉ đọc, không sửa file, không giao subagent. Dùng để biết còn bao nhiêu lỗi tồn đọng và nằm ở sổ nào. List and count unresolved issues recorded in devloopflow ledgers.
argument-hint: "[backlog | verify | review | <id task>]  (bỏ trống: mọi sổ)"
---

# open-issues

Input: `$ARGUMENTS`: bỏ trống (mọi sổ), hoặc một trong `backlog`, `verify`, `review`, hoặc `<id task>` (chỉ các lỗi của task đó).

Skill này CHỈ ĐỌC: không sửa, không tạo, không xoá file nào, không giao subagent, không đụng git. Chỉ báo điều đã đọc thấy trong file, không suy đoán; mục nào không đọc được thì ghi "Không đọc được", sổ không tồn tại thì ghi "Chưa có sổ". Lỗi đã sửa (`.devloopflow/errors/`) KHÔNG tính là tồn đọng.

## Ba sổ được đọc
| Nhóm | File | Tính là tồn đọng khi | Xử lý bằng |
|---|---|---|---|
| backlog | `.devloopflow/review/backlog/INDEX.md` nếu có (chỉ đọc bảng mục lục, không mở từng `B-<n>.md`; mọi dòng là tồn đọng), không thì bảng "Tổng hợp" của `.devloopflow/review/backlog.md` | Ô trạng thái của dòng dữ liệu là `chờ xử lý` hoặc `sửa một phần` | `/devloopflow:fix-backlog` |
| verify | `.devloopflow/verify/*/fails.md`, bảng "Tổng hợp" của từng task | Trạng thái `mở` (không tính `đã PASS` và `huỷ do đổi plan/spec`) | `/devloopflow:fix-verify <id>` rồi `/devloopflow:verify-ac <id> lại` |
| review | `.devloopflow/tasks/active/*.md`, mục "Lịch sử review" | Finding Critical/High/Medium của vòng review gần nhất chưa được ghi là đã sửa đúng | `/devloopflow:resume <id>` |

Nhóm `review` suy ra từ lịch sử trong task file nên kém chắc chắn hơn hai nhóm có trạng thái ghi sẵn: ghi rõ trong kết quả là "suy ra từ Lịch sử review" và dẫn id finding. Không rõ thì ghi "Không xác định được".

## Cách làm
1. Chọn nhóm theo `$ARGUMENTS`. Có `<id task>` thì chỉ đọc `verify/<id>/fails.md` và task `<id>` trong `tasks/active/` (và mục backlog có "Task nguồn" là id đó).
2. Đọc từng sổ trong nhóm, đếm đúng theo cột "Tính là tồn đọng khi". Không đoán trạng thái từ chữ ngoài cột trạng thái. Với backlog: Cách đếm (BẮT BUỘC, mọi skill đếm backlog): chỉ đếm theo ô của cột có tiêu đề `Trạng thái` trong từng DÒNG DỮ LIỆU của bảng "Tổng hợp" (`backlog.md`) hoặc bảng của `backlog/INDEX.md` (dòng bắt đầu bằng `| B-<n> |`, bỏ dòng tiêu đề và dòng `|---|`): xác định vị trí cột `Trạng thái` từ dòng tiêu đề, lấy đúng ô đó, cắt khoảng trắng, so khớp NGUYÊN ô với giá trị trạng thái — KHÔNG giả định trạng thái là ô cuối (bảng `backlog/INDEX.md` có thêm cột `Chi tiết` sau cột `Trạng thái`). Với `backlog.md`: tự kiểm số dòng dữ liệu = chờ xử lý + sửa một phần + đã sửa + bỏ; không khớp thì có ô trạng thái sai giá trị, liệt kê id của dòng đó thay vì đoán. Với `backlog/INDEX.md`: bảng chỉ có `chờ xử lý` hoặc `sửa một phần` (mục `đã sửa`/`bỏ` đã chuyển sang `archive/`), nên tồn đọng = tổng số dòng dữ liệu; ô nào không phải hai giá trị đó là sai, liệt kê id. TUYỆT ĐỐI không đếm số dòng hay số lần xuất hiện của cụm "chờ xử lý" trong file: cụm đó còn nằm ở tiêu đề, chú thích, khối "Chi tiết" và "Lịch sử trạng thái" nên sẽ đếm dư. Số báo cho user phải bằng đúng số mục liệt kê; không bao giờ đếm bằng cách tìm cụm chữ trong cả file.
3. In kết quả theo mẫu dưới.

## Mẫu kết quả
```
Lỗi tồn đọng: <tổng> (backlog <a> · verify <b> · review <c>)

backlog (<a>) — .devloopflow/review/backlog.md hoặc backlog/INDEX.md
- B-<n> [Low|Very Low] <Hẹp|Vừa|Rộng> <file>:<dòng> — <tóm tắt> (task nguồn <id>, ngày ghi <ngày>)

verify (<b>)
- <id task> / V<lần>-<k> [<loại>] AC-<n> — <tóm tắt> (phát hiện ở lần <n>)

review (<c>)
- <id task> / R<vòng>-<k> [Critical|High|Medium] <file>:<dòng> — <tóm tắt> (suy ra từ Lịch sử review, vòng sửa <k>/<giới hạn: 5 đầy đủ, 1 nhỏ>)

Làm tiếp: <lệnh cụ thể cho nhóm có nhiều nhất, hoặc "Không có lỗi tồn đọng">
```
- Nhóm có 0 mục: ghi `(0)` và bỏ liệt kê. Sổ chưa tồn tại: ghi "Chưa có sổ" thay cho số.
- Tóm tắt lấy nguyên văn một dòng từ sổ, không viết lại. Danh sách dài hơn 20 mục trong một nhóm: in 20 mục đầu và ghi "còn <n> mục nữa, xem <path>".

## Bất biến
- Chỉ đọc. Không tự sửa lỗi, không đổi trạng thái, không gọi `fix-backlog` hay `fix-verify` thay user.
- Không tính hai lần: một lỗi chỉ nằm ở một nhóm.
- Không bịa số liệu; số đếm phải khớp danh sách in ra. Đếm theo ô trạng thái của từng dòng dữ liệu, không đếm số lần xuất hiện của một cụm chữ trong file (cụm "chờ xử lý" còn nằm ở tiêu đề, chú thích và lịch sử).
- Không đụng git.
