---
name: review-code
description: Code review bằng subagent code-reviewer context sạch, tối đa 5 vòng sửa (vòng 4-5 leo thang model), finding có căn cứ file:dòng, finding Critical/High/Medium phải fix qua TDD (test tái hiện đỏ trước), finding Low/Very Low ghi thẳng vào backlog kèm phạm vi ảnh hưởng khi sửa. Dùng rời để review một thay đổi; cũng là bước 8 của /devloopflow:run. Clean-context code review.
argument-hint: "<id task | phạm vi review>"
---

# review-code

Trên Codex, gọi `code-reviewer` bằng `spawn_agent` với `fork_turns: "none"`, model dòng mạnh (`sol`), `reasoning_effort: "high"`. Khi gọi `tdd` sửa finding, dùng model dòng vừa (`terra`) (vòng sửa 4–5: `sol`) với cùng `fork_turns` và `reasoning_effort`. Chọn model ID thật của đúng dòng đó trong danh sách model của phiên: `../conventions/references/codex.md`.

Trên Claude Code, gọi `code-reviewer` bằng Agent tool với `subagent_type: "general-purpose"` và `model: "sonnet"`; gọi `tdd` sửa finding với `model: "sonnet"` (vòng sửa 4–5: `model: "opus"`). Luôn truyền `model`, không để kế thừa model phiên.

Trên OpenCode, gọi `code-reviewer` bằng công cụ `subagent` với `agent: "dlf-code-reviewer"` (diff lớn/rủi ro: agent mức mạnh, ví dụ `dlf-code-reviewer-strong`; chưa cấu hình: `general`), `prompt` = nội dung `role.md` + đầu vào; gọi `tdd` sửa finding với `agent: "dlf-tdd"` (vòng sửa 4–5: `dlf-tdd-strong`). Model chọn trong cấu hình agent: `../conventions/references/opencode.md`. Dùng DeepSeek: dùng dòng `flash` (bản mới nhất), effort theo mức (nhỏ `low`, vừa `high`, mạnh `max`) theo `../conventions/references/deepseek.md`.

Input: `$ARGUMENTS`.

Bước 0: đọc `../conventions/SKILL.md` và `.devloopflow/devloopflow.md` (nếu có).

Số bước (6, 7, 8, 9, 10) nhắc trong file này là số bước của flow `../run/SKILL.md`: bước 6 = skill `../tdd-task/SKILL.md`, bước 7 = chạy toàn bộ lint, typecheck, test và build (nếu có) của dự án, "Ghi lỗi (.devloopflow/errors/)" = skill `../record-error/SKILL.md`. Dùng rời thì thực hiện đúng các việc đó.

## Code review (tối đa 5 vòng sửa, leo thang model ở vòng sửa 4-5)
- Gọi subagent `code-reviewer` (context sạch). Chỉ truyền: path plan đã duyệt, path spec đã duyệt (`.devloopflow/specs/<id>.md`, nếu có), path task, lệnh test, `.devloopflow/errors/INDEX.md`, path `.devloopflow/MEMORY.md` (nếu có), path `.devloopflow/devloopflow.md` (nếu có), số vòng, các mục chờ xử lý trong `.devloopflow/review/backlog.md` (đã chuyển sang thư mục thì `backlog/INDEX.md`) cùng file (nếu có), và đường dẫn tài liệu tuyệt đối: `references/code-reviewer.md` (cạnh file này), `../record-error/templates/error.md`. Không truyền lập luận của agent chính.
- Subagent chỉ đọc và trả report. Ghi nguyên văn từng finding vào "Lịch sử review" của task.
- Phạm vi mỗi vòng:
  - Vòng 1 quét TOÀN BỘ phạm vi của plan.
  - Vòng ≥ 2 (sau mỗi vòng sửa) gồm hai phần: (a) kiểm từng finding vòng trước đã sửa đúng chưa; (b) quét lại TOÀN BỘ file đã đổi (không chỉ phần vừa sửa). Khi gọi vòng ≥ 2, ghi rõ cả hai phần trong prompt.
  - Danh sách "file đã đổi" truyền cho reviewer lấy từ bảng "File đã thay đổi" của task file, đối chiếu với `git status`/`git diff --stat` (chỉ đọc, không đụng git); lệch nhau thì dùng cả hai và ghi chú chỗ lệch.
- Vai trò và cách giao: `role.md`, `../conventions/references/nen-tang.md`.
- Dùng rời (không có task file): finding Low/Very Low cũng ghi thẳng vào backlog như trên (Task nguồn ghi "dùng rời"; không có mục task để ghi `R→B`).
- Dùng rời (không có plan/task file): xem "Chế độ dùng rời" trong `role.md`; số vòng và finding vòng trước do agent chính truyền. Danh sách file đã đổi lấy từ `git status`/`git diff --stat` hoặc phạm vi user chỉ định.
- Phạm vi là thư mục hoặc glob (ví dụ `src/auth/`, `src/**/*.ts`): agent chính liệt kê mọi file nguồn và test trong đó (bỏ file sinh tự động, `node_modules`, build output, file nhị phân), truyền danh sách đó cho `code-reviewer`. Không có diff để so nên reviewer đọc TOÀN BỘ nội dung các file đó, không chỉ phần mới đổi. Thư mục lớn (hơn khoảng 30 file): hỏi user thu hẹp hoặc chia theo module trước khi giao, không tự cắt bớt. Ghi phạm vi và số file đã review vào report.
- Phân loại finding của report: Critical, High và Medium vào vòng sửa ngay bên dưới. Low và Very Low KHÔNG vào vòng sửa và không tính vào 5 vòng sửa: agent chính ghi NGAY nguyên văn vào backlog theo mục "Backlog lỗi nhẹ" của `../conventions/SKILL.md` (kiểm ngưỡng tách thư mục trước khi ghi; ghi vào `.devloopflow/review/backlog.md`, tạo từ `../conventions/templates/backlog.md` nếu chưa có, hoặc thành file `backlog/B-<n>.md` kèm một dòng ở `INDEX.md` nếu đã tách; id `B-<n>` tăng dần toàn dự án; trạng thái `chờ xử lý`), kèm "Phạm vi ảnh hưởng khi sửa" reviewer đã xác định (xem `references/code-reviewer.md`), và dừng ở đó: KHÔNG ghi lại finding vào task file (`backlog.md` là nơi duy nhất giữ nó, mỗi mục đã có "Task nguồn"). Không còn bước quyết ở bước 10; xử lý sau bằng `/devloopflow:fix-backlog`. Finding Low/Very Low thiếu "Phạm vi ảnh hưởng khi sửa" thì gọi lại reviewer bổ sung, không tự điền. Report chỉ có finding Low/Very Low thì coi như review sạch (PASS).
- Finding Critical: ngay khi nhận report, báo user trong phiên (id, file:dòng, tóm tắt một dòng) rồi sửa Critical TRƯỚC các finding khác trong cùng vòng sửa. Critical vẫn nằm trong 5 vòng sửa và cổng dừng ở vòng sửa 3 như High/Medium.
- Có finding Critical/High/Medium → agent chính quay về bước 6, gọi subagent `tdd` fix (truyền finding nguyên văn kèm id, path plan, task, lệnh test, các file `.devloopflow/errors/` liên quan, path `.devloopflow/devloopflow.md` nếu có, path `.devloopflow/MEMORY.md` nếu có), theo thứ tự (vòng sửa 1-3: `tdd` thường; vòng sửa 4-5: `tdd` mới trên model mạnh hơn, xem `../conventions/SKILL.md` mục "Vòng sửa và leo thang model"):
  1. Đọc `.devloopflow/errors/INDEX.md`, kiểm lỗi này đã từng xảy ra chưa (đã có thì đọc cách fix cũ và áp dụng; lặp lần 2 cùng nguyên nhân gốc trong cùng task → dừng và báo user; "lặp" = lỗi đã được xác nhận sửa đúng rồi xuất hiện lại, finding chưa sửa đúng ở lần kiểm lại thì đi tiếp vòng sửa sau).
  2. Với MỖI finding Critical/High/Medium: viết test tái hiện (tên test gắn id finding, ví dụ `[R1-2]`, `[V1-1]`, `[B-1]`), chạy thấy FAIL đúng lý do, rồi mới sửa code cho test xanh, rồi refactor. Test xanh ngay thì dừng và báo user (xem `../tdd-task/references/tdd.md`), không tự bác bỏ finding. (Finding KHÔNG đổi hành vi — đặt tên, style, trùng lặp, code chết — không có test đỏ để viết: sửa là refactor dưới test xanh theo `../tdd-task/references/tdd.md` mục "Fix lỗi"; chạy test phủ đoạn đó trước (xanh), sửa, chạy lại sau (xanh); chưa có test phủ thì viết trước test đặc tả hành vi hiện tại. Finding về tài liệu: ghi "không áp dụng" cho test tái hiện và nêu lệnh kiểm thay thế.)
  3. Fix TẤT CẢ finding Critical, High và Medium, không bác bỏ, không bỏ sót. Finding Low và Very Low không nằm trong vòng sửa (xem mục phân loại ở trên), đã nằm trong `backlog.md`.
  4. Chạy bước 7 (toàn bộ lint, typecheck, test, build nếu có) phải xanh.
  5. Ghi `.devloopflow/errors/` (tạo mới hoặc cập nhật file cũ) sau khi test xanh, cho TỪNG finding đã sửa (xem mục "Ghi lỗi (.devloopflow/errors/)").
  6. CHỐT CHẶN: trong "Lịch sử review" của task, liệt kê từng finding đã sửa kèm path file `.devloopflow/errors/` tương ứng (hoặc lý do hợp lệ không ghi, xem mục "Ghi lỗi"). Chưa liệt kê đủ thì KHÔNG được gọi vòng review kế tiếp, kiểm AC hay đóng task.
  7. Gọi lại `code-reviewer` (vòng sau). Tối đa 5 vòng sửa; mỗi vòng sửa ghi nguyên văn report sửa của `tdd` và model đã dùng vào "Lịch sử review". Sau vòng sửa 3 mà còn finding Critical/High/Medium: DỪNG ở cổng thiết kế (xem `../conventions/SKILL.md`), hỏi user trước khi sang vòng sửa 4.
- Hết vòng sửa thứ 5 mà còn finding Critical/High/Medium: agent chính KHÔNG tự sửa. Liệt kê toàn bộ finding còn lại cho user (kèm bằng chứng) rồi dừng chờ user quyết. Sửa theo quyết định của user thì ghi quyết định đó vào task.

