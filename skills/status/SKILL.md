---
name: status
description: Xem task devloopflow đang ở bước nào và cần làm gì tiếp để tiếp tục - liệt kê task đang dở trong .devloopflow/tasks/active/ hoặc chi tiết một task (bước hiện tại, đã xong, đang chờ gì, lý do dừng, lệnh tiếp theo). Chỉ đọc, không sửa file nào, không giao subagent. Dùng khi quay lại sau khi dừng giữa chừng. Show where a devloopflow task stands and how to resume.
argument-hint: "[id task]  (bỏ trống: liệt kê mọi task đang dở)"
---

# status

Input: `$ARGUMENTS`: `<id task>` (dạng `YYYYMMDD-<slug>`) hoặc bỏ trống.

Skill này CHỈ ĐỌC: không sửa, không tạo, không xoá file nào, không giao subagent, không đụng git. Kết quả in ra phiên để user biết đang ở đâu và chạy lệnh nào tiếp. Muốn xem rồi làm tiếp luôn thì dùng `/devloopflow:resume`. Ghi nhận theo "Quy tắc ghi chép" của `../conventions/SKILL.md`: chỉ báo điều đã đọc thấy trong file, không đoán.

## Không truyền id: liệt kê
1. Liệt kê `.devloopflow/tasks/active/*.md` (bỏ `.gitkeep`). Không có thư mục hoặc không có file: báo "Không có task đang dở", gợi ý `/devloopflow:init` (nếu chưa có `.devloopflow/`) hoặc `/devloopflow:run <mô tả>` để bắt đầu task mới.
2. Với mỗi file đọc phần đầu (frontmatter) và mục "Trạng thái", "Blocked". In một bảng:

| Id | Status | Bước hiện tại | Đang chờ | Cập nhật lần cuối |
|---|---|---|---|---|

Cột "Cập nhật lần cuối" đọc từ trường `- Cập nhật lần cuối:` trong mục "Trạng thái" của task file; thiếu thì ghi "Chưa có". Bước hiện tại in kèm tên bước: theo bảng của `run` nếu task `mode: đầy đủ`, theo bảng của `small-task` nếu task `mode: nhỏ`.

3. Một task thì in luôn chi tiết như mục dưới. Nhiều task thì hỏi user muốn xem task nào, hoặc gợi ý `/devloopflow:status <id>`.

## Có id: chi tiết một task
Đọc theo thứ tự, mở file nào có thì đọc, thiếu thì ghi "Chưa có":
1. `.devloopflow/tasks/active/<id>.md` (không có thì thử `.devloopflow/tasks/completed/<id>.md`: nếu thấy, báo "Task đã hoàn thành" kèm ngày và dừng; không thấy cả hai: báo không tìm thấy, liệt kê id gần giống nếu có).
2. `.devloopflow/specs/<id>.md`: `status` (`draft` hoặc `approved`).
3. `.devloopflow/plans/draft/<id>.md`, `.devloopflow/plans/active/<id>.md`, `.devloopflow/approved/<id>.md`: plan đang ở đâu; ở `active/` thì đếm sub-task đã tick và chưa tick, và đếm riêng AC (`E2E-AC-n`, `ST-n.AC-k`) đã tick và chưa tick.
4. Mục "Lịch sử review" của task: số vòng review, số vòng sửa đã dùng (`<k>/<giới hạn>`, giới hạn = 5 với `mode: đầy đủ`, 1 với `mode: nhỏ`), finding Critical/High/Medium còn mở.
5. `.devloopflow/verify/<id>/fails.md`: số FAIL `mở`, `đã PASS`, `huỷ do đổi plan/spec`; mục "Lịch sử kiểm AC": kết quả mới nhất của từng AC.
6. Mục "Blocked" của task: lý do, lỗi còn lại, đề xuất.

In đúng mẫu này (rút từ file, không thêm suy đoán):
```
Task: <id>   Status: <planning | in_progress | blocked | completed>
Bước hiện tại: <số bước> — <tên bước>
Đã xong: <...>
Đang chờ: <ai làm gì, lấy từ bảng "Đang chờ" bên dưới>
Lý do dừng (nếu blocked): <nguyên văn mục Blocked>
Số liệu: spec <draft|approved|không có>; plan <draft|active|không có>; sub-task <đã xong>/<tổng>;
         review <n> vòng, vòng sửa <k>/<giới hạn: 5 đầy đủ, 1 nhỏ>, Critical/High/Medium còn mở <số>; FAIL mở <số>
Làm tiếp: <lệnh cụ thể>
```

## Tên bước
- Task `mode: đầy đủ` (theo `../run/SKILL.md`): 1 Khám phá · 2 Làm rõ · 2b Viết spec và duyệt spec · 3 Viết plan · 4 Cổng duyệt plan · 5 Kích hoạt · 6 TDD · 7 Kiểm tra toàn bộ · 8 Code review · 9 Kiểm AC · 10 Đóng task. Giới hạn vòng sửa: 5.
- Task `mode: nhỏ` (theo `../small-task/SKILL.md`): 1 Tạo task · 2 Khám phá ngắn · 3 Làm rõ · 4 Viết plan · 5 Cổng duyệt plan và kích hoạt · 6 TDD và kiểm tra toàn bộ · 7 Code review (1 vòng sửa) · 8 Kiểm AC · 9 Đóng task. Giới hạn vòng sửa: 1.

## Đang chờ gì và làm tiếp thế nào
Với task `mode: nhỏ`, đọc số bước theo bảng của `small-task`: bước 8 = Kiểm AC (tương đương bước 9 của `run`), bước 9 = Đóng task (tương đương bước 10 của `run`); các tình trạng bên dưới áp dụng tương ứng (ví dụ "9, FAIL mở > 0" là bước 8 của task nhỏ).

| Bước / tình trạng | Đang chờ | Làm tiếp |
|---|---|---|
| 2 làm rõ | User trả lời câu hỏi | `/devloopflow:resume <id>` |
| 2b, spec `draft` | User đọc và nói rõ "duyệt spec" | Đọc `.devloopflow/specs/<id>.md`, rồi `/devloopflow:resume <id>` |
| 4, plan ở `plans/draft/` | User đọc và nói rõ "duyệt" plan | Đọc `.devloopflow/plans/draft/<id>.md`, rồi `/devloopflow:resume <id>` |
| 6 TDD | Agent chính giao tiếp sub-task; dừng nếu `blocked` (plan sai, test xanh ngay, lỗi lặp lần 2...) | `/devloopflow:resume <id>` (nếu `blocked` thì quyết theo mục Blocked trước) |
| 8, vòng sửa 3 xong còn Critical/High/Medium (mode đầy đủ) | User quyết tiếp tục hay đổi hướng | Trả lời quyết định, rồi `/devloopflow:resume <id>` |
| 8, hết 5 vòng còn Critical/High/Medium (mode đầy đủ) | User quyết | Như trên |
| 7 (mode nhỏ), sau 1 vòng sửa còn Critical/High/Medium | User quyết chuyển sang `run` hay cách khác | Trả lời quyết định, rồi `/devloopflow:resume <id>` |
| 9, FAIL `mở` > 0 | User sửa, hoặc nhờ plugin sửa | `/devloopflow:fix-verify <id>` rồi `/devloopflow:verify-ac <id> lại`; hoặc tự sửa rồi `verify-ac <id> lại` |
| 9, "Lệch tài liệu" | User quyết đổi plan hay đổi tài liệu | Quyết, rồi `/devloopflow:resume <id>` |
| 9, FAIL `mở` = 0, mọi AC PASS | Không chờ gì | `/devloopflow:resume <id>` (sang bước 10) |
| `completed` | Không | Không |

Task file không khớp thực tế (ví dụ spec đã `approved` nhưng task vẫn ghi bước 2b; plan đã ở `approved/` nhưng task ghi bước 4): báo rõ chỗ lệch và nói file nào là bằng chứng; KHÔNG tự sửa task file. `/devloopflow:resume <id>` sẽ đọc lại và đi tiếp theo trạng thái thật.

## Bất biến
- Chỉ đọc. Không sửa task file, không đổi `status`, không tiếp tục task thay user: tiếp tục luôn là `/devloopflow:resume <id>`.
- Không bịa số liệu: mục nào không đọc được thì ghi "Chưa có" hoặc "Không đọc được".
- Không đụng git.
