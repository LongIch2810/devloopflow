---
name: resume
description: Tiếp tục task devloopflow đang dở - cho biết task đang ở bước nào (như status) rồi làm tiếp luôn từ đúng chỗ dừng theo flow của run, không bao giờ coi cổng duyệt là đã qua. Dùng khi quay lại sau khi dừng giữa chừng và muốn chạy tiếp; chỉ muốn xem thì dùng status. Resume an interrupted devloopflow task from where it stopped.
argument-hint: "[id task]  (bỏ trống: dùng task đang dở duy nhất, hoặc hỏi chọn)"
---

# resume

Khi tiếp tục trên Codex, mọi lời gọi subagent dùng đúng model theo `../run/SKILL.md`: `spawn_agent` với `fork_turns: "none"`, `reasoning_effort: "high"`; model theo mức: `explorer` → dòng nhỏ (`luna`); `planner`, `spec-reviewer`, `code-reviewer`, `ac-verifier` → dòng mạnh (`sol`); `tdd` → dòng vừa (`terra`) (vòng sửa 4–5: `sol`). Chọn model ID thật của đúng dòng đó trong danh sách model của phiên: `../conventions/references/codex.md`.

Khi tiếp tục trên Claude Code, mọi lời gọi subagent dùng Agent tool với `subagent_type: "general-purpose"` và LUÔN truyền `model` theo `../run/SKILL.md`: `explorer` → `haiku`; `planner` → `opus` kèm `effort: "high"`; `spec-reviewer`/`code-reviewer`/`ac-verifier`/`tdd` → `sonnet` (vòng sửa 4–5 của `tdd`: `opus`).

Khi tiếp tục trên OpenCode, mọi lời gọi subagent dùng công cụ `subagent` với `agent` theo vai trò (`dlf-explorer`, `dlf-spec-reviewer`, `dlf-planner`, `dlf-tdd`, `dlf-code-reviewer`, `dlf-ac-verifier`; chưa cấu hình thì `general`), `prompt` = nội dung file role.md của vai trò (đường dẫn tuyệt đối, bỏ frontmatter) + đầu vào; vòng sửa 4–5 dùng agent mức mạnh (`dlf-tdd-strong`). Model chọn trong cấu hình agent: `../conventions/references/opencode.md`. Dùng DeepSeek: dùng dòng `flash` (bản mới nhất), effort theo mức (nhỏ `low`, vừa `high`, mạnh `max`) theo `../conventions/references/deepseek.md`.

Input: `$ARGUMENTS`: `<id task>` (dạng `YYYYMMDD-<slug>`) hoặc bỏ trống.

`status` chỉ xem đang ở đâu; `resume` xem rồi làm tiếp luôn. Task có `mode: nhỏ` thì làm tiếp theo `../small-task/SKILL.md` (không theo `run`), không tự chuyển sang đầy đủ; "Bước hiện tại" của task `mode: nhỏ` theo số bước của `small-task` (1–9), không theo số bước của `run`: xem bảng riêng bên dưới. Skill này không có logic riêng của flow: nó dùng `../status/SKILL.md` để biết trạng thái và `../run/SKILL.md` (hoặc `../small-task/SKILL.md` với task `mode: nhỏ`) để làm tiếp.

Bước 0: đọc `../conventions/SKILL.md` và `.devloopflow/devloopflow.md` (nếu có), như `run`.

## Các bước
1. **Chọn task.**
   - Có id: dùng id đó.
   - Không có id: liệt kê `.devloopflow/tasks/active/*.md` (bỏ `.gitkeep`). Không có task nào: báo "Không có task đang dở", gợi ý `/devloopflow:run <mô tả>` rồi dừng. Đúng một task: dùng task đó và nói rõ id đã chọn. Nhiều task: hỏi user chọn một, MỘT lượt, rồi dừng chờ.
   - Id chỉ có trong `.devloopflow/tasks/completed/`: báo "Task đã hoàn thành" và dừng.
2. **Cho user thấy trạng thái.** Làm đúng quy trình "Có id: chi tiết một task" của `../status/SKILL.md` (chỉ đọc) và in kết quả (bước hiện tại, đã xong, đang chờ gì, số liệu). Không in lệnh "Làm tiếp" vì skill này làm tiếp luôn.
3. **Đối chiếu file với thực tế.** Task file lệch với file thật (ví dụ spec đã `approved` nhưng task ghi bước 2b; plan đã ở `approved/` nhưng task ghi bước 4): lấy file thật làm chuẩn, báo rõ chỗ lệch, cập nhật "Bước hiện tại" trong task file cho đúng, rồi đi tiếp.
4. **Quyết định theo tình trạng.**

| Tình trạng | Resume làm gì |
|---|---|
| `completed` | Dừng, không làm gì |
| `blocked` | Đọc mục "Blocked" của task. Nếu lý do đã được giải quyết trong file (ví dụ `fails.md` hết mục `mở` và mọi AC PASS; plan mới đã được duyệt) thì đặt `status: in_progress` và đi tiếp. Nếu chưa giải quyết thì trình lý do + đề xuất + các lựa chọn cho user, hỏi MỘT lượt rồi dừng chờ quyết. KHÔNG tự quyết thay user |
| Bước 2 (làm rõ) | Hỏi lại các câu còn chưa được trả lời, theo `run` bước 2 |
| Bước 2b, spec `draft` | Trình lại spec cho user duyệt (theo `run` bước 2b). Dừng chờ "duyệt spec" |
| Bước 3 | Gọi `planner` tiếp (hoặc đọc plan nháp đã có) theo `run` bước 3 |
| Bước 4, plan ở `plans/draft/` | Trình lại plan, nhắc user đọc, dừng chờ "duyệt" |
| Bước 6 | Đọc plan active và task file, tìm sub-task chưa tick, tiếp tục TDD từ sub-task đó (theo `run` bước 6). Không làm lại sub-task đã tick |
| Bước 7 | Chạy lại toàn bộ lint, typecheck, test, build (theo `run` bước 7) |
| Bước 8 | Tiếp review theo số vòng trong "Lịch sử review": còn finding Critical/High/Medium mở thì quay vòng sửa kế tiếp, tuân thủ cổng dừng ở vòng sửa 3 và giới hạn 5 vòng (theo `run` bước 8) |
| Bước 9, còn FAIL `mở` | Trình lại từng FAIL còn `mở` (đọc `fails.md`). Hỏi user: nhờ `/devloopflow:fix-verify <id>` (sửa rồi tự kiểm lại một lần; khuyên dùng), hay tự sửa rồi chạy `verify-ac <id> lại`. Dừng chờ |
| Bước 9, không còn FAIL `mở`, mọi AC PASS | Sang bước 10 (theo `run`) |
| Bước 10 | Soát điều kiện đóng task rồi đóng (theo `run` bước 10); lỗi nhẹ đã nằm trong backlog, nhắc user `/devloopflow:fix-backlog`; kèm tóm tắt chưa commit của 10d |

### Task `mode: nhỏ` (số bước theo `../small-task/SKILL.md`)

| Tình trạng | Resume làm gì |
|---|---|
| `completed` | Dừng, không làm gì |
| `blocked` | Như bảng trên: lý do đã được giải quyết trong file thì đặt `status: in_progress` và đi tiếp; chưa giải quyết thì hỏi user MỘT lượt rồi dừng chờ quyết |
| Bước 2 (khám phá ngắn) | Làm tiếp khám phá ngắn theo `small-task` bước 2 |
| Bước 3 (làm rõ) | Hỏi lại các câu còn chưa được trả lời, theo `small-task` bước 3 |
| Bước 4 (viết plan) | Gọi `planner` tiếp (hoặc đọc plan nháp đã có) theo `small-task` bước 4 |
| Bước 5, plan ở `plans/draft/` | Trình lại plan, nhắc user đọc, dừng chờ "duyệt" (`small-task` bước 5) |
| Bước 6 (TDD và kiểm tra toàn bộ) | Đọc plan active và task file, làm tiếp sub-task duy nhất còn chưa tick + kiểm tra toàn bộ theo `small-task` bước 6 |
| Bước 7 (review 1 vòng sửa) | Tiếp review theo số vòng trong "Lịch sử review": còn finding Critical/High/Medium mở thì quay vòng sửa kế tiếp (tối đa 1 vòng sửa); sau vòng sửa vẫn còn thì dừng, trình user (theo `small-task` bước 7) |
| Bước 8 (kiểm AC), còn FAIL `mở` | Trình lại từng FAIL còn `mở` (đọc `fails.md`). Hỏi user: nhờ `/devloopflow:fix-verify <id>` (sửa rồi tự kiểm lại một lần; khuyên dùng), hay tự sửa rồi chạy `verify-ac <id>` lại. Dừng chờ |
| Bước 8 (kiểm AC), không còn FAIL `mở`, mọi AC PASS | Sang bước 9 (`small-task`): đóng task |
| Bước 9 (đóng task) | Soát điều kiện đóng task rồi đóng theo `small-task` bước 9; lỗi nhẹ đã nằm trong backlog, nhắc user `/devloopflow:fix-backlog`; kèm tóm tắt chưa commit của 10d |

5. Từ đây mọi việc theo `../run/SKILL.md` (task `mode: nhỏ`: theo `../small-task/SKILL.md`): cập nhật "Bước hiện tại" và "Cập nhật lần cuối" mỗi lần sang bước mới, giữ cổng duyệt, điều kiện dừng và nguyên tắc bất biến của `run`/`small-task`.

## Cổng duyệt không bao giờ được coi là đã qua
Spec và plan chỉ được coi là đã duyệt khi file đã ở trạng thái duyệt (spec `status: approved`, plan đã ở `plans/active/` và `approved/`) hoặc user nói rõ "duyệt" trong phiên này. Phiên cũ từng trình mà chưa thấy bằng chứng duyệt trong file thì trình lại và chờ. Im lặng, khen, hay việc user chạy `resume` không phải là duyệt.

## Bất biến
- Không tự quyết thay user ở bất kỳ điểm dừng nào (xem "Điều kiện dừng" trong `run`).
- Không làm lại việc đã xong (sub-task đã tick, vòng review đã ghi), không xoá lịch sử trong task file.
- Mọi quy tắc của `run` giữ nguyên (tdd viết code, subagent context sạch review và kiểm AC, không đụng git).
- Không bịa trạng thái: không đọc được thì ghi "Không đọc được" và hỏi user.
