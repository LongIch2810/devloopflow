---
name: run
description: Chạy TOÀN BỘ quy trình phát triển có cổng duyệt plan - khám phá, làm rõ, spec, plan, duyệt, TDD theo sub-task, review, kiểm AC, đóng task, ghi .devloopflow/errors/ - bằng cách điều phối các skill devloopflow và subagent. Dùng cho tính năng hoặc thay đổi lớn trong mọi dự án. Run the full dev workflow (explore, spec, plan, approval gate, TDD, review, AC verification).
argument-hint: "<mô tả task> | <id task đang dở trong .devloopflow/tasks/active/>"
---

# /devloopflow:run <task>

Trên Codex, mỗi lần gọi subagent dùng `spawn_agent` với `fork_turns: "none"` và `reasoning_effort: "high"`, model theo mức: `explorer` → dòng nhỏ (`luna`); `planner`, `spec-reviewer`, `code-reviewer`, `ac-verifier` → dòng mạnh (`sol`); `tdd` → dòng vừa (`terra`) (vòng sửa 4–5: `sol`). Chọn model ID thật của đúng dòng đó trong danh sách model của phiên: `../conventions/references/codex.md`.

Trên Claude Code, mỗi lần gọi subagent dùng Agent tool với `subagent_type: "general-purpose"` và LUÔN truyền `model` (không truyền thì kế thừa model phiên): `explorer` → `model: "haiku"`; `planner` → `model: "opus"` kèm `effort: "high"`; `spec-reviewer`, `code-reviewer`, `ac-verifier`, `tdd` → `model: "sonnet"` (vòng sửa 4–5 của `tdd`: `model: "opus"`).

Trên OpenCode, mỗi lần gọi subagent dùng công cụ `subagent` với `agent` là subagent theo vai trò (`dlf-explorer`, `dlf-spec-reviewer`, `dlf-planner`, `dlf-tdd`, `dlf-code-reviewer`, `dlf-ac-verifier`; chưa cấu hình thì `general`), `description` ngắn và `prompt` = nội dung file role.md của vai trò (đường dẫn tuyệt đối, bỏ frontmatter) + đầu vào; model chọn trong cấu hình agent theo mức (vòng sửa 4–5 dùng agent mức mạnh, ví dụ `dlf-tdd-strong`): `../conventions/references/opencode.md`.

Dùng DeepSeek (qua Claude Code, Codex hoặc OpenCode): dùng dòng `flash` (bản mới nhất) cho cả ba mức, effort theo mức (nhỏ `low`, vừa `high`, mạnh `max`) theo `../conventions/references/deepseek.md` và bảng trong `../conventions/references/nen-tang.md`.

Input: `$ARGUMENTS`.
- Trùng id (dạng `YYYYMMDD-<slug>`) đã có trong `.devloopflow/tasks/active/` → đọc `.devloopflow/tasks/active/<id>.md`, xem `status` và "Bước hiện tại", tiếp tục từ bước đang dở (task `planning` nghĩa là plan chưa được duyệt, chưa được code; task `blocked` ở bước 9 thì đọc `.devloopflow/verify/<id>/fails.md` và trình lại các FAIL còn `mở`; nếu `fails.md` không còn mục `mở` (mục `huỷ do đổi plan/spec` không tính) và mọi AC PASS thì đặt `status: in_progress`, "Bước hiện tại": 10; task `blocked` vì dừng ở bước 6 (plan sai) thì sau khi plan mới được user duyệt đặt `in_progress` và tiếp tục bước 6).
- Ngược lại là mô tả task mới → `<id>` = `YYYYMMDD-<slug-ngan>`.
- Việc NHỎ, rõ, ít rủi ro (không quá 2 file nguồn, không đổi API công khai, dữ liệu, quyền, bảo mật hay dependency, không quá 3 AC): dùng `/devloopflow:small-task <mô tả>` thay vì `run`. Task đang dở có `mode: nhỏ` thì làm tiếp bằng `../small-task/SKILL.md`, không bằng skill này. Agent chính không tự chuyển việc sang `small-task`; chỉ gợi ý khi việc đáp ứng điều kiện và để user quyết.


## Cách các skill ghép lại
Skill này chỉ điều phối; mỗi bước giao việc cho một skill có thể dùng rời. Bước 0: đọc `../conventions/SKILL.md` (quy tắc ghi chép, thư mục, .devloopflow/errors/, cách giao subagent) và `.devloopflow/devloopflow.md` của dự án (nếu có) và `.devloopflow/MEMORY.md` (nếu có: kinh nghiệm của các task trước; agent chính chọn mục liên quan theo `[tag]` và truyền path cho `planner`, `tdd`, `code-reviewer`). Số bước dưới đây là số bước của flow này.

| Bước | Skill | Việc |
|---|---|---|
| 1 | `../explore/SKILL.md` | Khám phá |
| 2b | `../write-spec/SKILL.md` | Viết spec, cổng duyệt spec (việc nhỏ, rõ: user có thể bỏ qua) |
| 2-3 | `../write-plan/SKILL.md` | Làm rõ, viết plan |
| 6 | `../tdd-task/SKILL.md` | TDD từng sub-task (code mới) |
| 8 | `../review-code/SKILL.md` | Code review, tối đa 5 vòng sửa (vòng 4-5 leo thang model) |
| 9 | `../verify-ac/SKILL.md` | Kiểm AC chạy một lần; FAIL thì dừng, user sửa rồi gọi verify-ac chạy lại riêng |
| 9 (khi có FAIL) | `../fix-verify/SKILL.md` | Sửa các FAIL còn mở trong `fails.md` |
| 8, 9, 10 | `../record-error/SKILL.md` | Ghi .devloopflow/errors/ |
| 10b | `../sync-docs/SKILL.md` | Cập nhật `devloopflow.md` (tự động, báo lại) và tài liệu liên quan bị lỗi thời (user duyệt từng chỗ) |
| 10c | `../reflect/SKILL.md` | Ghi kinh nghiệm đã đúc kết vào `.devloopflow/MEMORY.md` |

Quyền và logic xuyên bước (cổng duyệt, task file, số vòng, điều kiện dừng) nằm ở file này. Cách giao subagent trên Claude Code, Codex, OpenCode và với DeepSeek: `../conventions/references/nen-tang.md`. Template task: `templates/task.md` (cạnh file này).

## Thư mục làm việc (tự tạo nếu thiếu; mặc định, `.devloopflow/devloopflow.md` có thể đổi)
Tất cả nằm trong `.devloopflow/` ở gốc dự án (chi tiết: `../conventions/SKILL.md`).
- `.devloopflow/specs/<id>.md`: spec thiết kế (làm cái gì, vì sao), `status: draft` rồi `approved`; sau khi duyệt chỉ đổi khi user duyệt lại (ghi changelog).
- `.devloopflow/plans/draft/`, `.devloopflow/plans/active/`, `.devloopflow/plans/completed/`: plan nháp / đã duyệt đang làm / đã xong.
- `.devloopflow/approved/<id>.md`: bản plan ĐÃ DUYỆT, không sửa. Review và kiểm AC đối chiếu vào đây. Chỉ đổi khi user duyệt thay đổi plan (ghi changelog); ngoại lệ duy nhất: khi đóng task (bước 10) chỉ thêm `status: completed` + link evidence.
- `.devloopflow/tasks/active/`, `.devloopflow/tasks/completed/`: mỗi task lớn 1 file `<id>.md`, tạo ngay sau bước 1 (`status: planning`).
- `.devloopflow/verify/<id>/`: `report-<n>.md` và `fails.md` (tóm tắt, được commit; `fails.md` là sổ FAIL còn mở / đã PASS / huỷ do đổi plan/spec để làm việc sau) và thư mục `evidence/` (bằng chứng thô: log, screenshot, script; bị `.devloopflow/.gitignore` chặn, không lên git).
- `.devloopflow/errors/`: mỗi lỗi 1 file + `.devloopflow/errors/INDEX.md` (1 dòng/lỗi: `[tag] tóm tắt → file`).
- `.devloopflow/review/backlog.md` (hoặc thư mục `backlog/` khi đã phình): sổ lỗi nhẹ (Low, Very Low) reviewer báo, ghi thẳng ở bước 8, xử lý sau; được commit (chi tiết: `../conventions/SKILL.md`).
- `.devloopflow/.gitignore`: chặn `verify/*/evidence/`; được commit.
- `.devloopflow/MEMORY.md`: bộ nhớ kinh nghiệm của dự án do `reflect` ghi sau mỗi task; được commit (chi tiết: `../conventions/SKILL.md`).

## Quy tắc ghi chép
Áp dụng cho plan, task, error, verify-report và mọi file ghi ra: xem `../conventions/SKILL.md`. Bắt buộc đọc trước khi bắt đầu.

## Chất lượng plan
Tiêu chuẩn: một agent khác chưa thấy cuộc trò chuyện, chỉ đọc plan + docs dự án, phải làm đúng mà không cần hỏi lại. Plan là ngoại lệ của "bullet ngắn": rõ ràng, chi tiết, đầy đủ, nhưng vẫn bullet/bảng, không văn xuôi lan man. Chi tiết + ví dụ tốt/xấu + checklist: `../write-plan/references/writing-plan.md`.
- Cụ thể tuyệt đối: path file, tên hàm/class/biến, kiểu dữ liệu, giá trị mẫu. Cấm: "xử lý phù hợp", "tối ưu", "v.v.", "tương tự", "tuỳ chọn", "nếu cần", TBD, TODO.
- Mọi quy tắc nghiệp vụ, field, endpoint, bảng đều dẫn nguồn; không có thì "CHƯA CÓ NGUỒN" và hỏi user.
- Mỗi sub-task độc lập kiểm thử được, đủ chi tiết cho 1 lượt TDD; quá lớn thì tách.
- AC đo bằng giá trị cụ thể (input mẫu → output/status/message). Mỗi AC ánh xạ ≥ 1 test có tên; mỗi test có input + expected. Có ma trận AC ↔ test.
- Có "Thiết kế tổng thể", "Ngoài phạm vi", "Giả định" (user đã xác nhận hoặc có nguồn), `depends_on` theo thứ tự phụ thuộc.

## Vai trò
- Agent chính: khám phá, hỏi user (chỉ agent chính hỏi được), kiểm plan, điều phối subagent, kiểm lại kết quả của `tdd` (tự chạy test), cập nhật plan/task file, ghi `.devloopflow/errors/`. Agent chính KHÔNG tự viết code production.
- `explorer` (subagent, model nhỏ, chỉ đọc): tìm tài liệu và vị trí code liên quan đến task ở bước 1; không kết luận, không sửa. Agent chính đọc lại và kiểm mọi path nó trả về.
- `planner` (subagent, model mạnh nhất): viết/cập nhật plan; chỉ ghi `.devloopflow/plans/draft/<id>.md`. Hợp đồng gọi: `../write-plan/references/planner.md`.
- `tdd` (subagent, model vừa, effort cao): làm TDD từng sub-task và fix finding review/kiểm AC ở bước 6; ghi code và test của dự án; không hỏi được user (gặp tình huống cần quyết thì trả report DỪNG). Hợp đồng gọi: `../tdd-task/references/tdd.md`. Vòng sửa 4-5: `tdd` mới trên model mạnh hơn (xem `../conventions/SKILL.md` mục "Vòng sửa và leo thang model").
- `spec-reviewer` (subagent context sạch, model vừa, chỉ đọc): đọc thử spec ở bước 2b như người xây chưa thấy cuộc trò chuyện.
- `code-reviewer`, `ac-verifier` (subagent context sạch): xem các bước 8, 9.

## .devloopflow/errors/ được đọc ở 6 thời điểm
Danh sách 6 thời điểm và cách đọc: `../conventions/SKILL.md`.

## Flow

### 1. Khám phá (agent chính + subagent explorer; cơ chế: skill `explore`)
- Gọi subagent `explorer` (model nhỏ, chỉ đọc). Truyền: mô tả task NGUYÊN VĂN của user, cấu trúc thư mục gốc của dự án và của các thư mục tài liệu và mã nguồn chính (agent chính tự dò bằng cách liệt kê thư mục, không giả định tên thư mục), path các file hướng dẫn dự án nếu có (`CLAUDE.md`, `AGENTS.md`, `README`...) và path tuyệt đối `.devloopflow/devloopflow.md` (nếu có). Không truyền lập luận của agent chính. Explorer trả: từ khóa đã tìm, tài liệu liên quan (path:dòng + trích nguyên văn), vị trí code liên quan (path:dòng + ký hiệu), quy tắc bắt buộc của dự án, mục "CHƯA TÌM THẤY".
- Agent chính ĐỌC LẠI kết quả của explorer, không tin mù: mở từng path, xác nhận file tồn tại và đoạn trích khớp nguyên văn; path không có thật hoặc trích sai thì loại bỏ và ghi lại. Đọc đầy đủ các tài liệu chính (CLAUDE.md/AGENTS.md/README, kiến trúc, quy tắc code, PRD/spec, plan cũ, code module liên quan, lệnh test/lint/chạy app). Tự dò thêm nếu từ khóa của explorer chưa phủ hết (ví dụ tài liệu quan hệ gián tiếp).
- Mỗi fact ghi kèm path nguồn.
- Mục "CHƯA TÌM THẤY" của explorer (đã kiểm lại) đưa thẳng vào câu hỏi ở bước 2.
- Đọc `.devloopflow/errors/` theo quy trình trên (explorer không thay việc này); giữ danh sách lỗi liên quan (path + quy tắc phòng tránh nguyên văn) để truyền cho planner.
- Đọc `.devloopflow/MEMORY.md` (nếu có) và giữ các mục liên quan task (id `M-<n>`, một dòng) để truyền cho planner, tdd, code-reviewer; mục "Ý của user" mâu thuẫn với yêu cầu mới thì đưa vào câu hỏi ở bước 2.
- Tạo `.devloopflow/tasks/active/<id>.md` theo `templates/task.md` (cạnh file này) với `status: planning`, "Bước hiện tại": 2, "Cập nhật lần cuối": <ngày>; trường `spec:` điền path spec khi spec được duyệt ở bước 2b (hoặc ghi "Bỏ qua spec: <lý do user nêu>"). Từ đây mọi lịch sử (review, AC verification) và điểm dừng `blocked` đều ghi vào file này; mỗi lần sang bước mới cập nhật "Bước hiện tại" và "Cập nhật lần cuối".

### 2. Làm rõ (agent chính)
- Liệt kê điểm mơ hồ hoặc chưa có tài liệu kiểm chứng; hỏi user 1 lượt, đánh số, mỗi câu kèm đề xuất + lý do.
- Không hỏi điều docs đã trả lời. Lặp đến khi hết mơ hồ.
- Giữ câu hỏi và câu trả lời nguyên văn của user để truyền cho planner.

### 2b. Viết spec và cổng duyệt spec (agent chính; cơ chế: skill `write-spec`)
- Agent chính viết `.devloopflow/specs/<id>.md` theo `../write-spec/templates/spec.md` từ kết quả bước 1-2 và hội thoại với user, đọc `.devloopflow/MEMORY.md` (mục "Ý của user" và "Đã học được" liên quan task) để spec đúng ý user đã ghi; "Câu hỏi mở" phải rỗng.
- Giao subagent `spec-reviewer` (context sạch, chỉ đọc; truyền thêm path `.devloopflow/devloopflow.md` (nếu có) và path `.devloopflow/MEMORY.md` (nếu có), để kiểm spec không trái ý user đã ghi) đọc thử spec MỘT lần theo `../write-spec/SKILL.md`; câu hỏi "của user" gom hỏi một lượt, cập nhật spec, không gọi lại.
- Trình user path spec + tóm tắt + "Quyết định của agent" rồi DỪNG. Chỉ qua cổng khi user nói rõ duyệt spec; góp ý thì sửa, ghi changelog, trình lại.
- Việc nhỏ, rõ: nếu user nói bỏ qua spec thì sang bước 3, ghi "Bỏ qua spec: <lý do>" vào task; agent chính không tự bỏ qua.
- Chưa duyệt spec thì KHÔNG gọi `planner`. Cập nhật task: "Bước hiện tại": 2b khi đang chờ duyệt spec.

### 3. Viết plan (subagent planner; cơ chế: skill `write-plan`)
- Truyền cho `planner` thêm path spec đã duyệt, path `.devloopflow/devloopflow.md` (nếu có) và path `.devloopflow/MEMORY.md` (nếu có); plan phải khớp spec (không thêm ngoài phạm vi, không trái ràng buộc, mỗi mục tiêu của spec ánh xạ ≥ 1 AC). Plan lệch spec thì sửa plan, hoặc đề xuất đổi spec để user duyệt lại.
- Agent chính gọi `planner` theo `../write-plan/references/planner.md`. Planner viết `.devloopflow/plans/draft/<id>.md` theo `../write-plan/templates/plan.md` + `../write-plan/references/writing-plan.md`, rồi tự chạy "Kiểm tra sẵn sàng".
- Planner trả về: path plan, kết quả checklist, "Câu hỏi cho user" (mọi chỗ "CHƯA CÓ NGUỒN"/mơ hồ), giả định cần xác nhận.
- Còn câu hỏi → agent chính hỏi user (quay lại bước 2), gọi planner lại kèm câu trả lời nguyên văn. Lặp đến khi planner không còn câu hỏi và checklist đạt hết.
- Agent chính ĐỌC TOÀN BỘ plan, mở kiểm các path nguồn được dẫn (có thật, nội dung khớp), kiểm checklist. Sai/thiếu/bịa → gửi lại planner kèm nhận xét cụ thể. Có spec đã duyệt: tự kiểm plan khớp spec (mỗi mục tiêu của spec có ≥ 1 AC, plan không vượt "Phi mục tiêu", không trái "Ràng buộc"); lệch thì gửi lại planner. Không trình duyệt plan chưa đạt. Không có bước audit bằng subagent: plan do user tự review ở bước 4.

### 4. CỔNG DUYỆT
- Chỉ trình user khi agent chính đã đọc toàn bộ plan và plan đạt checklist của planner (bước 3). Plan do user tự review, không có audit bằng subagent.
- Báo user path plan + tóm tắt ngắn trong phiên (có spec thì nêu mỗi mục tiêu của spec ứng với AC nào), nhắc user đọc plan, rồi DỪNG chờ.
- User sửa thẳng file draft → agent chính đọc lại file rồi trình lại.
- User góp ý bằng lời → agent chính gọi planner lại kèm góp ý nguyên văn + path plan hiện tại, rồi đọc lại toàn bộ plan trước khi trình lại.
- Chỉ qua cổng khi user nói rõ duyệt/approve. Im lặng hay khen không phải là duyệt.

### 5. Kích hoạt (agent chính)
- Chuyển draft → `.devloopflow/plans/active/<id>.md` (status: approved, điền approved_at).
- Copy NGUYÊN VĂN bản duyệt → `.devloopflow/approved/<id>.md`.
- Cập nhật `.devloopflow/tasks/active/<id>.md`: `status: in_progress`, "Bước hiện tại": 6.

### 6. TDD (Red → Green → Refactor; cơ chế: skill `tdd-task`, `../tdd-task/references/tdd.md`)
- Agent chính gọi subagent `tdd` cho MỖI sub-task (theo thứ tự `depends_on`). Hợp đồng gọi, đầu vào và đầu ra: `../tdd-task/references/tdd.md`. Agent chính không tự viết code production.
- Kỷ luật theo superpowers: KHÔNG có code production nếu chưa có test đỏ trước; mỗi AC đi Red → Xác minh Red → Green → Xác minh Green (toàn bộ test dự án) → Refactor. Truyền cho `tdd` path tuyệt đối của `../tdd-task/references/tdd.md` và `../tdd-task/references/writing-good-tests.md`. Truyền thêm path `.devloopflow/devloopflow.md` (nếu có), path `.devloopflow/MEMORY.md` (nếu có) và các mục `M-<n>` liên quan sub-task.
- Áp dụng cho CẢ code mới của từng sub-task LẪN việc fix lỗi do code-reviewer/ac-verifier báo (bước 8, 9 quay về đây). Có bug thì viết test tái hiện đỏ trước rồi mới sửa; không bao giờ sửa lỗi khi chưa có test.

TRƯỚC khi viết test của mỗi sub-task (subagent `tdd` làm):
- Đọc lại mục "Lỗi cũ liên quan" của sub-task trong plan, mở lại các file `.devloopflow/errors/` được dẫn.
- Sub-task đụng module/lớp mới chưa có trong plan → đọc lại `.devloopflow/errors/INDEX.md`, mở thêm file liên quan.
- Agent chính ghi vào task file "Đã đọc errors: <danh sách file>" cho sub-task này, lấy từ report của `tdd`.
- Test của sub-task phải phủ các quy tắc phòng tránh liên quan.

Sau mỗi sub-task: agent chính đọc report của `tdd` (phải có output Red và Green nguyên văn cho từng AC; thiếu Red của AC nào thì gửi lại `tdd`) và TỰ chạy lại test của sub-task cùng toàn bộ test dự án (không chỉ tin report); đạt thì tick plan active (từng dòng `- [ ] ST-n.AC-k` của sub-task có Red và Green, test viết trước, Tiến độ) và cập nhật task file. Report trạng thái DỪNG (plan sai/thiếu, phải sửa test cũ, lỗi lặp lần 2, không chạy được test, cần quyết định ngoài plan) → agent chính dừng và báo user, không tự quyết thay `tdd`.
Thấy plan sai/thiếu → DỪNG, đề xuất sửa cho user. User đồng ý hướng sửa → gọi `planner` viết bản cập nhật (kèm changelog) vào `.devloopflow/plans/draft/<id>.md`, rồi trình duyệt như bước 4; sau khi duyệt mới copy sang `.devloopflow/plans/active/` và `.devloopflow/approved/`. Plan mới được duyệt thì bộ đếm vòng sửa của review đếm lại từ vòng 1 (review lại toàn bộ phạm vi theo plan mới).

### 7. Kiểm tra toàn bộ
- Chạy mọi lệnh kiểm tra trong plan (lint, typecheck, test, và build nếu dự án có lệnh build: lấy từ plan hoặc `.devloopflow/devloopflow.md`; dự án không có lệnh build thì ghi "Không có lệnh build" vào task). Chép nguyên output từng lệnh. Lint sạch không thay được build. Đỏ thì fix trước khi sang bước sau.

### 8. Code review (tối đa 5 vòng sửa, leo thang model ở vòng sửa 4-5; cơ chế: skill `review-code`)
- Gọi subagent `code-reviewer` (context sạch). Chỉ truyền: path plan đã duyệt, path spec đã duyệt (`.devloopflow/specs/<id>.md`, nếu có), path task, lệnh test, `.devloopflow/errors/INDEX.md`, path `.devloopflow/MEMORY.md` (nếu có), path `.devloopflow/devloopflow.md` (nếu có), số vòng, các mục chờ xử lý trong `.devloopflow/review/backlog.md` (đã chuyển sang thư mục thì `backlog/INDEX.md`) cùng file (nếu có), và đường dẫn tài liệu tuyệt đối: `../review-code/references/code-reviewer.md`, `../record-error/templates/error.md`. Không truyền lập luận của agent chính.
- Subagent chỉ đọc và trả report. Ghi nguyên văn từng finding vào "Lịch sử review" của task.
- Phạm vi mỗi vòng:
  - Vòng 1 quét TOÀN BỘ phạm vi của plan.
  - Vòng ≥ 2 (sau mỗi vòng sửa) gồm hai phần: (a) kiểm từng finding vòng trước đã sửa đúng chưa; (b) quét lại TOÀN BỘ file đã đổi (không chỉ phần vừa sửa). Khi gọi vòng ≥ 2, ghi rõ cả hai phần trong prompt.
  - Danh sách "file đã đổi" truyền cho reviewer lấy từ bảng "File đã thay đổi" của task file, đối chiếu với `git status`/`git diff --stat` (chỉ đọc, không đụng git); lệch nhau thì dùng cả hai và ghi chú chỗ lệch.
- Phân loại finding của report: Critical, High và Medium vào vòng sửa ngay bên dưới. Low và Very Low KHÔNG vào vòng sửa và không tính vào 5 vòng sửa: agent chính ghi NGAY nguyên văn vào backlog theo mục "Backlog lỗi nhẹ" của `../conventions/SKILL.md` (kiểm ngưỡng tách thư mục trước khi ghi; ghi vào `.devloopflow/review/backlog.md`, tạo từ `../conventions/templates/backlog.md` nếu chưa có, hoặc thành file `backlog/B-<n>.md` kèm một dòng ở `INDEX.md` nếu đã tách; id `B-<n>` tăng dần toàn dự án; trạng thái `chờ xử lý`), kèm "Phạm vi ảnh hưởng khi sửa" reviewer đã xác định (xem `../review-code/references/code-reviewer.md`), và dừng ở đó: KHÔNG ghi lại finding vào task file (`backlog.md` là nơi duy nhất giữ nó, mỗi mục đã có "Task nguồn"). Không còn bước quyết ở bước 10; xử lý sau bằng `/devloopflow:fix-backlog`. Finding Low/Very Low thiếu "Phạm vi ảnh hưởng khi sửa" thì gọi lại reviewer bổ sung, không tự điền. Report chỉ có finding Low/Very Low thì coi như review sạch (PASS).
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

### 9. Kiểm AC (chạy một lần; FAIL thì dừng, user sửa rồi gọi verify-ac chạy lại riêng; cơ chế: skill `verify-ac`)
- Trước khi gọi: đảm bảo `.devloopflow/.gitignore` có dòng `verify/*/evidence/` (chưa có thì tạo từ `../conventions/templates/devloopflow-gitignore`).
- Chuẩn bị TRƯỚC khi giao và nhận kết quả theo `../verify-ac/SKILL.md`: tạo `.devloopflow/verify/<id>/` và `evidence/`, xác định `<n>`, truyền mục "Nơi ghi" (path đích tuyệt đối của `report-<n>.md` và `fails.md`, thư mục `evidence/`, nội dung `fails.md` hiện có nếu có). Subagent ghi bằng chứng thô vào `evidence/` và TRẢ VỀ report cùng `fails.md` dạng văn bản (Claude Code chặn subagent ghi file báo cáo); agent chính ghi NGUYÊN VĂN vào hai path đích rồi mở lại xác nhận đủ mục theo template.
- Gọi subagent `ac-verifier`, truyền thêm danh sách path tài liệu nguồn của dự án liên quan (lấy từ mục "Khám phá" của plan) và path spec đã duyệt `.devloopflow/specs/<id>.md` (nếu có) và path `.devloopflow/devloopflow.md` (nếu có) và path `.devloopflow/MEMORY.md` (nếu có; mục "Hay quên" liên quan thành case kiểm thêm). verify-ac đối chiếu chứng cứ với plan VÀ với các tài liệu đó (xem "Đối chiếu chứng cứ").
- Subagent chỉ chạy kiểm tra, ghi bằng chứng và trả report.
- Kiểm AC báo "Lệch tài liệu" (plan khác tài liệu dự án) → dừng và báo user, không tự fix, không tự chọn bên nào.
- Có FAIL (không phải Lệch tài liệu) → agent chính DỪNG: KHÔNG tự sửa, KHÔNG tự chạy lại verify-ac. Trình user từng FAIL (id `V1-<k>`, nguyên văn, path bằng chứng, "Test tái hiện đề xuất"); task `status: blocked`, ghi lý do vào task và dẫn path `.devloopflow/verify/<id>/fails.md` (sổ FAIL do `ac-verifier` lưu; mọi FAIL còn mở nằm ở đó). Cách ngắn nhất: `/devloopflow:fix-verify <id>` sửa các FAIL còn `mở` rồi TỰ chạy lại `verify-ac` một lần cho các mục vừa sửa; nếu mọi AC PASS thì tiếp tục `/devloopflow:resume <id>` để đóng task. User cũng có thể tự sửa (hoặc `/devloopflow:tdd-task` với FAIL nguyên văn rồi `/devloopflow:record-error`), sau đó gọi `/devloopflow:verify-ac <id>` chạy lại riêng (mặc định các mục trạng thái `mở` trong `fails.md`). Tiếp tục task: `/devloopflow:run <id>`.
- FAIL không được bỏ qua hay chấp nhận: mọi AC phải PASS (theo kết quả của lần kiểm AC gần nhất của từng AC) và `.devloopflow/verify/<id>/fails.md` không còn mục `mở` mới sang bước 10 (mục `huỷ do đổi plan/spec` không tính là `mở`). Muốn đổi AC/plan thì qua quy trình duyệt ở bước 4; AC bị bỏ khỏi plan đã duyệt lại thì FAIL của nó thành `huỷ do đổi plan/spec` khi `verify-ac` chạy lại (cần dòng Changelog ghi user duyệt), không phải do agent chính tự đóng. Nếu user cho rằng kiểm AC sai: user yêu cầu verify-ac chạy lại kèm chỉ dẫn, hoặc đổi plan/AC qua quy trình duyệt; AC vẫn phải PASS có bằng chứng.
- User yêu cầu agent chính sửa FAIL (thay vì tự sửa): dùng skill `fix-verify` (`../fix-verify/SKILL.md`), tức giao MỘT lần `tdd` theo quy trình bước 8 (test tái hiện gắn `[V1-k]`, bước 7 gồm build, ghi `.devloopflow/errors/` và liệt kê path trong "Lịch sử kiểm AC"), rồi tự chạy lại `verify-ac` đúng một lần cho các mục vừa sửa (xem `../fix-verify/SKILL.md` bước 8) và DỪNG nếu còn FAIL. Không có vòng sửa, không leo thang model, không review sau verify-ac. Report `tdd` trạng thái DỪNG (ví dụ test tái hiện xanh ngay) → dừng và báo user như bước 8.
- Dẫn path report vào "Lịch sử kiểm AC" của task.

## Đối chiếu chứng cứ (kiểm AC)
- Với MỖI AC, kiểm AC kết luận "Đúng / Sai" bằng cách so 3 thứ: (a) kết quả thật vừa thu được (output lệnh, response curl, screenshot, log test), (b) kết quả mong đợi trong plan, (c) tài liệu nguồn của dự án mà quy tắc đó xuất phát (spec của task `.devloopflow/specs/<id>.md`, PRD, API spec, quy tắc, schema, code hiện có). Ngoài từng AC còn đối chiếu cấp tính năng với spec (mục "Đối chiếu spec" trong report): mục tiêu có AC Đúng, không làm thừa phi mục tiêu, không rơi vào phản mục tiêu, tuân thủ ràng buộc.
- Mỗi AC trong báo cáo ghi: trích NGUYÊN VĂN từ tài liệu (kèm path:dòng); kết quả thật nguyên văn (hoặc path file bằng chứng); kết luận; nếu Sai ghi chỗ lệch cụ thể.
- Kiểm AC tự mở và đọc tài liệu nguồn, không chỉ dựa vào đoạn trích trong plan.
- Chỉ kết luận Đúng khi (a) khớp (b) và (b) khớp (c). Khớp plan nhưng lệch tài liệu → "Lệch tài liệu": ghi cả hai nguyên văn, đánh FAIL, không tự quyết bên nào đúng.
- Hành vi tài liệu không nói rõ: ghi "Tài liệu không quy định" và đưa vào đề xuất, không tự suy ra đúng/sai.
- Chứng cứ phải thật: chỉ ghi kết quả của lệnh/bước đã thực sự chạy; không có chứng cứ thì AC là FAIL. Chứng cứ đủ để người khác kiểm lại: lệnh/bước đã chạy, input, output, thời điểm, path file trong `.devloopflow/verify/<id>/evidence/`.

### 10. Đóng task
**Finding Low/Very Low:** đã ghi thẳng vào backlog (`.devloopflow/review/backlog.md` hoặc `backlog/`) ở bước 8, không có gì để quyết ở bước này. Báo user số mục mới đã vào backlog (id `B-<n>`) và nhắc `/devloopflow:fix-backlog`.

**10b. Cập nhật tài liệu liên quan (skill `sync-docs`):** trước khi chuyển completed, chạy `../sync-docs/SKILL.md` cho task này: soát `.devloopflow/devloopflow.md` (tự cập nhật chỗ lỗi thời đã kiểm chứng, báo lại trước/sau) và `AGENTS.md`, `CLAUDE.md`, `README`, tài liệu trong `docs/` xem có câu nào bị task làm lỗi thời; với các tài liệu này đề xuất sửa kèm bằng chứng, DỪNG chờ user duyệt từng chỗ rồi mới sửa. User từ chối hoặc không có gì cần sửa thì ghi vào mục "Cập nhật tài liệu" của task và đi tiếp.

**10c. Ghi kinh nghiệm (skill `reflect`):** hỏi user MỘT câu: "Có điều gì bạn muốn plugin nhớ từ task này không (cách bạn muốn làm, điều hay bị quên)?" (user nói không thì bỏ qua); rồi chạy `../reflect/SKILL.md` kèm câu trả lời nguyên văn làm ghi chú của user: đúc kết điều hay quên, điều đã học, ý của user, điều làm quy trình chậm hoặc sai của task này vào `.devloopflow/MEMORY.md` (có bằng chứng và "lần sau làm gì"). Task thuận lợi thì ghi "Không có bài học mới", không bịa. Báo user các mục vừa ghi.

**10d. Tóm tắt thay đổi chưa commit (chỉ đọc):** trước khi báo xong, chạy `git status --short` và `git diff --stat` (chỉ đọc, không `add`, `commit` hay `push`) rồi báo user: (1) số file đang thay đổi; (2) đối chiếu với bảng "File đã thay đổi" của task: file có trong git nhưng không có trong bảng, hoặc ngược lại, thì liệt kê là "lệch" (không tự xử lý); (3) file mới của `.devloopflow/` (spec, plan, task, `verify/`, `errors/`, `memory/`, `review/`) nằm trong nhóm nên commit cùng code. Kết thúc bằng một dòng: `Chưa commit: <n> file. Plugin không tự commit; bạn commit khi sẵn sàng.` Không phải git repo hoặc không chạy được git thì ghi "Không kiểm được git" và đi tiếp.

Điều kiện: test xanh, review cuối sạch (không còn finding Critical/High/Medium), mọi AC PASS có bằng chứng (theo kết quả của lần kiểm AC gần nhất của từng AC) và `.devloopflow/verify/<id>/fails.md` không còn mục `mở` (mục `huỷ do đổi plan/spec` không tính), `.devloopflow/errors/` đã ghi đủ cho mọi finding đã sửa (kiểm AC đã kiểm, xem `../verify-ac/references/ac-verifier.md`), `sync-docs` đã xong (mọi đề xuất được user duyệt hoặc từ chối) và `reflect` đã ghi.
- `.devloopflow/plans/active` → `.devloopflow/plans/completed`; `.devloopflow/tasks/active` → `.devloopflow/tasks/completed`, `status: completed`.
- `.devloopflow/approved/<id>.md`: chỉ thêm `status: completed` + link evidence.
- Báo user ngắn gọn, gồm kết quả 10d.

## Trước khi fix lỗi và Ghi lỗi (.devloopflow/errors/)
Xem `../record-error/SKILL.md` (đọc INDEX, kiểm lỗi đã từng xảy ra, quy tắc ghi lỗi, chốt chặn). Bước 8, 9 và 10 dựa vào đó.

## Điều kiện dừng và báo cáo ngay trong phiên
- Hết 5 vòng sửa của review mà còn lỗi: không tự sửa, liệt kê cho user và chờ quyết (xem bước 8).
- Cùng 1 lỗi (cùng nguyên nhân gốc) xuất hiện lần 2 (đã được xác nhận sửa đúng rồi xuất hiện lại; finding chưa sửa đúng thì đi tiếp vòng sửa sau).
- Dừng ở vòng sửa 3 (cổng thiết kế): sau vòng sửa 3 vẫn còn finding Critical/High/Medium (cũ chưa sửa đúng, hoặc mới phát sinh ở lần quét lại) (xem `../conventions/SKILL.md`): không sang vòng sửa 4, trình user quyết tiếp tục hay đổi hướng.
- Plan phải thay đổi.
- Plan lệch spec đã duyệt mà không sửa được trong plan (cần đổi spec): dừng, user duyệt lại spec.
- Kiểm AC báo "Lệch tài liệu".
- Kiểm AC báo FAIL: dừng, task `blocked`, trình user (không tự sửa, không tự chạy lại verify-ac); mọi AC phải PASS mới đóng.
- Không chạy được test/app.
- Test tái hiện của một finding xanh ngay (chờ user quyết, xem `../tdd-task/references/tdd.md`).

Khi dừng: giữ task ở `.devloopflow/tasks/active/`, `status: blocked`, ghi lý do + lỗi còn lại + đề xuất. KHÔNG chuyển completed.

## Nguyên tắc bất biến
- Không viết code production trước khi plan được duyệt. Không đoán; không có tài liệu kiểm chứng thì hỏi.
- Plan do `planner` viết; code và test do `tdd` viết; review và kiểm AC do subagent context sạch (plan do user tự review); agent chính không tự viết code và không tự review code.
- Chỉ subagent `tdd` được sửa code và test của dự án (theo lệnh của agent chính); tài liệu của dự án (`AGENTS.md`, `CLAUDE.md`, README, `docs/`) chỉ được sửa bởi agent chính trong skill `sync-docs`, từng chỗ user đã duyệt; các subagent khác KHÔNG sửa code dự án: planner chỉ ghi `.devloopflow/plans/draft/<id>.md`; spec-reviewer và code-reviewer chỉ đọc; ac-verifier chỉ ghi trong `.devloopflow/verify/<id>/`.
- code-reviewer và ac-verifier KHÔNG sửa code dự án, KHÔNG sửa test. Mọi fix do subagent `tdd` làm theo TDD (test tái hiện FAIL trước, fix sau).
- Không sửa, xoá hay skip test để cho pass.
- Docs của dự án mâu thuẫn skill này thì theo docs dự án.
- Không tuyên bố xong/pass/đã sửa/build ok khi chưa chạy lệnh kiểm ngay trong lượt đó và đọc hết output (xem `../conventions/SKILL.md` mục "Không tuyên bố khi chưa kiểm chứng"); không tin lời báo của subagent mà không tự kiểm.
- Không đụng tới git (không tạo nhánh, commit, push); chỉ được đọc `git status` và `git diff --stat` ở 10d và khi đối chiếu file đã đổi.
- Tuân thủ "Quy tắc ghi chép": không tóm tắt, không cắt bớt, không bịa.
