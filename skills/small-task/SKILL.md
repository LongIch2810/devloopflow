---
name: small-task
description: Làm một thay đổi NHỎ, rõ, ít rủi ro với quy trình rút gọn (bỏ spec và explorer, plan một sub-task, review một vòng sửa) nhưng giữ mọi chốt chặn lõi - user duyệt plan, test đỏ trước khi code, tdd viết code, review và kiểm AC bằng subagent context sạch, mọi AC PASS có bằng chứng. Dùng khi sửa không quá 2 file nguồn, không đổi API công khai, dữ liệu, quyền, bảo mật hay dependency, không quá 3 AC; việc lớn dùng run. Do a small, low-risk change with a lighter flow.
argument-hint: "<mô tả task nhỏ> | <id task nhỏ đang dở trong .devloopflow/tasks/active/>"
---

# /devloopflow:small-task <task>

Dành cho thay đổi nhỏ, rõ, ít rủi ro, để không phải qua toàn bộ nghi thức của `/devloopflow:run`. Các chốt chặn lõi KHÔNG đổi: không code khi plan chưa được user duyệt, TDD đỏ trước, `tdd` viết code (agent chính không tự viết code production), review và kiểm AC bằng subagent context sạch, mọi AC PASS có bằng chứng, không đụng git.

Cách giao subagent giống `run` (xem `../run/SKILL.md` và `../conventions/references/nen-tang.md`):
- Codex: `spawn_agent` với `fork_turns: "none"`, `reasoning_effort: "high"`; `planner`, `code-reviewer`, `ac-verifier` → `model: "gpt-6.1-sol"`; `tdd` → `model: "gpt-6.1-terra"`.
- Claude Code: Agent tool với `subagent_type: "general-purpose"` và LUÔN truyền `model`: `planner` → `opus` kèm `effort: "high"`; `code-reviewer`, `ac-verifier`, `tdd` → `sonnet`.

Input: `$ARGUMENTS`.
- Trùng id (dạng `YYYYMMDD-<slug>`) có trong `.devloopflow/tasks/active/` với `mode: nhỏ` → tiếp tục từ "Bước hiện tại" của task (xem `../resume/SKILL.md`).
- Ngược lại là mô tả task nhỏ mới → `<id>` = `YYYYMMDD-<slug-ngan>`.
- Bỏ trống: hỏi user MỘT câu "Bạn muốn làm thay đổi nhỏ nào?" rồi dừng chờ.

Bước 0: đọc `../conventions/SKILL.md` và `.devloopflow/devloopflow.md` (nếu có). Chưa có `.devloopflow/` thì gợi ý `/devloopflow:init` rồi dừng.

## Điều kiện vào (agent chính kiểm; user vẫn là người quyết)
Sửa không quá 2 file nguồn (không tính test); không đổi API công khai, schema/migration, quyền hay xác thực, bảo mật, dependency; không đụng module có mục `Hay quên` liên quan trong `MEMORY.md`; AC không quá 3. Không đủ điều kiện thì nói rõ điều kiện nào không đạt và đề nghị `/devloopflow:run <mô tả>`. User vẫn muốn chạy nhỏ thì ghi nguyên văn lời user vào task và đi tiếp; các điều kiện thoát bên dưới vẫn áp dụng.

## Các bước
1. **Tạo task** `.devloopflow/tasks/active/<id>.md` từ `../run/templates/task.md`, `mode: nhỏ`, `status: planning`, ghi "Bỏ qua spec: task nhỏ" và kết quả kiểm điều kiện vào (kèm lời user nếu có). Id, thư mục và quy tắc ghi chép như `run`.
2. **Khám phá ngắn (agent chính, không giao `explorer`):** đọc đúng file liên quan, `.devloopflow/errors/INDEX.md` và file lỗi khớp, bản đồ `.devloopflow/MEMORY.md` (vùng khớp, mở `memory/M-<n>.md` cần thiết), `.devloopflow/review/backlog.md` (đã chuyển sang thư mục thì `backlog/INDEX.md`) (mục `chờ xử lý` cùng file). Mọi path và fact ghi vào plan phải tự mở kiểm.
3. **Làm rõ:** hỏi user mọi điểm mơ hồ trong MỘT lượt, mỗi câu kèm đề xuất; không đoán.
4. **Plan (`planner`):** giao theo `../write-plan/references/planner.md`, truyền `mode: nhỏ`. Plan theo `../write-plan/templates/plan.md`, giữ mọi tiêu đề; các mục "Thiết kế tổng thể", "Thay đổi dữ liệu", "API contract tổng", "Rủi ro" được ghi một dòng "Không áp dụng (task nhỏ): <lý do>" khi thật sự không có. Bắt buộc có: Mục tiêu, Lỗi cũ cần tránh, Phạm vi, AC (mỗi AC một dòng `- [ ]`), MỘT sub-task với Interfaces, Test viết trước, Ma trận AC ↔ test, Lệnh kiểm tra, Câu hỏi mở rỗng, Kiểm tra sẵn sàng. Agent chính đọc toàn bộ plan và kiểm path nguồn như `run` bước 3; cần hơn một sub-task thì thoát (xem "Thoát").
5. **CỔNG DUYỆT (giữ nguyên):** trình path plan và tóm tắt ngắn, nhắc user đọc, rồi DỪNG. Chỉ qua cổng khi user nói rõ "duyệt". Im lặng hay khen không phải là duyệt. Sau đó kích hoạt như `run` bước 5 (draft → `plans/active/`, copy nguyên văn sang `approved/`, `status: in_progress`).
6. **TDD:** `../tdd-task/SKILL.md` cho sub-task duy nhất (Red → Verify Red → Green → Verify Green → Refactor; agent chính tự chạy lại test và đối chiếu). Rồi kiểm tra toàn bộ (lint, typecheck, test, build) như `run` bước 7. Tick AC và test trong plan active như `run`.
7. **Review (`review-code`), MỘT vòng review và tối đa MỘT vòng sửa:** Critical/High/Medium sửa bằng `tdd` (test tái hiện đỏ trước) rồi ghi `.devloopflow/errors/` (`../record-error/SKILL.md`); Low/Very Low ghi thẳng vào `.devloopflow/review/backlog.md` kèm phạm vi ảnh hưởng như `run` bước 8. Sau vòng sửa mà còn Critical/High/Medium thì DỪNG, `status: blocked`, trình user: chuyển sang `/devloopflow:run` (plan phải đổi thì duyệt lại) hoặc quyết cách khác.
8. **Kiểm AC (`verify-ac`) một lần:** như `run` bước 9. FAIL hoặc "Lệch tài liệu" thì DỪNG, `status: blocked`, trình user; sửa bằng `/devloopflow:fix-verify <id>` (tự kiểm lại một lần), rồi `/devloopflow:resume <id>`.
9. **Đóng task:** như `run` bước 10: `sync-docs` (10b), `reflect` (10c), tóm tắt chưa commit (10d, chỉ đọc), chuyển plan và task sang `completed`. Điều kiện đóng như `run`: test xanh, không còn finding Critical/High/Medium, mọi AC PASS có bằng chứng, `fails.md` không còn mục `mở`, `errors/` đã ghi đủ.

## Thoát khỏi task nhỏ (dừng, hỏi user chuyển sang `/devloopflow:run`; plan phải đổi thì duyệt lại)
- Phát hiện thay đổi cần chạm API công khai, dữ liệu, quyền, bảo mật hoặc dependency.
- Cần sửa quá 2 file nguồn.
- Có finding Critical.
- Cần sub-task thứ hai.
Khi thoát: đặt task `blocked`, ghi lý do vào task; đổi `mode: đầy đủ` chỉ sau khi user đồng ý.

## Bất biến
- Mọi bất biến của `../run/SKILL.md` (mục "Nguyên tắc bất biến") giữ nguyên: không code production trước khi plan duyệt, `tdd` mới được sửa code và test, không sửa/skip test để pass, không tuyên bố xong khi chưa chạy lệnh kiểm, không bịa, không đụng git (chỉ đọc `git status` và `git diff --stat` ở 10d).
- Agent chính KHÔNG tự chuyển một việc lớn thành task nhỏ; chỉ gợi ý `small-task` khi việc đáp ứng điều kiện vào, và để user quyết.
