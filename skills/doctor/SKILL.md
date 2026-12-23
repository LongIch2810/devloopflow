---
name: doctor
description: Kiểm môi trường để devloopflow chạy được - phiên bản plugin đang chạy so với bản mới nhất, bộ khung .devloopflow/ của dự án đủ chưa, sổ nào đang phình quá ngưỡng (MEMORY.md, errors/INDEX.md, backlog), giao thử một subagent để biết có gọi được và ghi được file vào .devloopflow/verify/ không (lỗi hay gặp khi verify-ac), Playwright MCP có trong phiên không. Chỉ báo, không tự sửa. Dùng khi mới cài, sau khi cập nhật plugin, hoặc khi subagent báo không ghi được file. Diagnose the devloopflow environment.
argument-hint: "[nhanh]  (nhanh: bỏ bước giao thử subagent)"
---

# doctor

Input: `$ARGUMENTS`: `nhanh` thì bỏ mục 5 (không giao subagent, không ghi file); bỏ trống là kiểm đầy đủ.

Bước 0: đọc `../conventions/SKILL.md` và `.devloopflow/devloopflow.md` (nếu có). Skill này CHỈ BÁO, không tự sửa gì và không tự chạy `init` hay lệnh cập nhật plugin thay user. Ngoại lệ DUY NHẤT: file thử ở mục 5, do chính skill này tạo và xoá. Không đụng git. Chỉ báo điều đã đọc hoặc đã chạy thật, không suy đoán; mục nào không kiểm được thì ghi "Không kiểm được" kèm lý do.

## Các mục kiểm
1. **Phiên bản plugin.**
   - Đang chạy: đọc `version` trong `../../.claude-plugin/plugin.json` (hoặc `../../.codex-plugin/plugin.json` khi chạy trên Codex; trên OpenCode, đọc từ repo/bản clone chứa thư mục `skills` đang được cấu hình, cùng file `.claude-plugin/plugin.json`), tính từ thư mục chứa file này. Skill copy rời vào `.opencode/skills/` không có manifest thì ghi "Không kiểm được phiên bản (skill copy rời)".
   - Mới nhất: `gh api repos/LongIch2810/devloopflow/releases/latest --jq .tag_name`; không có `gh` thì `git ls-remote --tags https://github.com/LongIch2810/devloopflow` lấy tag lớn nhất. Không có mạng hoặc công cụ thì "Không kiểm được".
   - Lệch thì in lệnh cập nhật (README mục "Cập nhật lên bản mới"): Claude Code `/plugin marketplace update devloopflow-dev`, `/plugin update devloopflow@devloopflow-dev`, `/reload-plugins`; Codex `codex plugin marketplace upgrade devloopflow-dev`, `codex plugin add devloopflow@devloopflow-dev`; OpenCode cập nhật bản repo nguồn (`git pull`) rồi nạp lại config/khởi động lại phiên (nếu skill được copy vào `.opencode/skills/` thì copy lại bản mới).
2. **Bộ khung `.devloopflow/`.** Đối chiếu với mục "Bộ khung `.devloopflow/`" trong `../init/SKILL.md`: thiếu thư mục hay file nào thì liệt kê tên; thiếu `devloopflow.md` hoặc thiếu nhiều thì đề xuất `/devloopflow:init`. Có `.devloopflow.md` ở gốc dự án (file cũ) thì báo.
3. **Định dạng cũ cần chuyển.** `.devloopflow/MEMORY.md` còn khối `### M-<n>` bên trong file (cấu trúc cũ, chưa có thư mục `memory/`) thì báo "sẽ tự chuyển ở lần `reflect` hoặc `remember` kế tiếp" (xem "Chuyển bản cũ" trong `../conventions/SKILL.md`).
4. **Sổ có phình quá ngưỡng không** (chỉ đếm, không dọn):
   - `MEMORY.md` (bản đồ): quá khoảng 60 dòng, hoặc một vùng quá 10 dòng.
   - `errors/INDEX.md`: quá khoảng 100 dòng (xem "Giữ INDEX gọn" trong `../record-error/SKILL.md`).
   - Backlog lỗi nhẹ: số mục tồn đọng (`chờ xử lý` hoặc `sửa một phần`), báo để user biết (xử lý bằng `/devloopflow:fix-backlog`). Cách đếm (BẮT BUỘC, mọi skill đếm backlog): chỉ đếm theo ô của cột có tiêu đề `Trạng thái` trong từng DÒNG DỮ LIỆU của bảng "Tổng hợp" (`backlog.md`) hoặc bảng của `backlog/INDEX.md` (dòng bắt đầu bằng `| B-<n> |`, bỏ dòng tiêu đề và dòng `|---|`): xác định vị trí cột `Trạng thái` từ dòng tiêu đề, lấy đúng ô đó, cắt khoảng trắng, so khớp NGUYÊN ô với giá trị trạng thái — KHÔNG giả định trạng thái là ô cuối (bảng `backlog/INDEX.md` có thêm cột `Chi tiết` sau cột `Trạng thái`). Với `backlog.md`: tự kiểm số dòng dữ liệu = chờ xử lý + sửa một phần + đã sửa + bỏ; không khớp thì có ô trạng thái sai giá trị, liệt kê id của dòng đó thay vì đoán. Với `backlog/INDEX.md`: bảng chỉ có `chờ xử lý` hoặc `sửa một phần`, nên tồn đọng = tổng số dòng dữ liệu; ô khác hai giá trị đó là sai, liệt kê id. TUYỆT ĐỐI không đếm số dòng hay số lần xuất hiện của cụm "chờ xử lý" trong file: cụm đó còn nằm ở tiêu đề, chú thích, khối "Chi tiết" và "Lịch sử trạng thái" nên sẽ đếm dư. Ghi cả tổng số mục và số mục theo từng trạng thái; ô trạng thái sai giá trị thì liệt kê id. Còn là `review/backlog.md` mà quá 30 mục hoặc khoảng 300 dòng thì báo "sẽ tự tách thành thư mục `backlog/` ở lần ghi kế tiếp" (xem "Backlog lỗi nhẹ" trong `../conventions/SKILL.md`); đã là thư mục thì báo số mục ở `INDEX.md` và `archive/`.
5. **Subagent gọi được và ghi được file không** (bỏ qua khi `nhanh`). Đây là chỗ hay hỏng nhất khi `verify-ac` chạy:
   - Giao MỘT subagent rẻ theo `../conventions/references/nen-tang.md` (Claude Code: `subagent_type: "general-purpose"`, `model: "haiku"`; Codex: `spawn_agent` với `fork_turns: "none"`, model dòng nhỏ (`luna`), `reasoning_effort: "medium"` — model ID thật của dòng đó trong phiên, xem `../conventions/references/codex.md`; OpenCode: công cụ `subagent` với `agent: "dlf-explorer"` hoặc `explore`/`general` (chưa cấu hình), `prompt` = vai trò + nhiệm vụ; model chọn trong cấu hình agent theo mức nhỏ — xem `../conventions/references/opencode.md`; DeepSeek: `../conventions/references/deepseek.md`), nhiệm vụ: ghi file `<đường dẫn tuyệt đối>/.devloopflow/verify/.doctor/probe.md` với nội dung đúng một dòng `ok <thời điểm>` bằng công cụ ghi file (không dùng redirect của shell), đọc lại file, trả đúng nội dung vừa đọc và lỗi nguyên văn nếu có.
   - Agent chính tự mở file đó xác nhận có thật và nội dung khớp (không tin report), rồi xoá file `probe.md` và thư mục `.doctor` (chỉ hai thứ này).
   - Ghi chú: file thử tên `probe.md` không phải file báo cáo; Claude Code chặn subagent ghi file kiểu báo cáo (ví dụ `report-<n>.md`, lỗi "Subagents should return findings as text, not write report files"), nên `verify-ac` trả report dạng văn bản và agent chính ghi (xem `../verify-ac/SKILL.md`); đừng coi lỗi đó là thiếu quyền. Kết quả: gọi được subagent hay không (lỗi nguyên văn, ví dụ "Agent type not found" nghĩa là sai cách gọi); model đã chọn có hợp lệ không; ghi được file hay không (lỗi nguyên văn). Không ghi được thì in cách khắc phục: Claude Code thêm `Write(.devloopflow/verify/**)` vào `permissions.allow` của `.claude/settings.json`; Codex dùng sandbox `workspace-write` (multi-agent bật theo mặc định, không cần `multi_agent = true`); OpenCode kiểm `permissions` của agent cho phép `edit` trong `.devloopflow/verify/.doctor/*` (và `shell` nếu cần; xem `../conventions/references/opencode.md`).
6. **Playwright MCP** (kiểm AC giao diện): trong danh sách công cụ của phiên có công cụ Playwright MCP hay không (Claude Code: tiền tố `mcp__playwright__`; Codex: theo tên công cụ MCP của phiên; OpenCode: tên dạng `playwright_<tool>` hoặc qua `execute`/Code Mode — xem `../conventions/references/opencode.md`). Không có thì ghi "AC giao diện không kiểm bằng trình duyệt được; cài Playwright MCP của plugin hoặc chạy phiên có MCP".
7. **Lệnh của dự án:** `.devloopflow/devloopflow.md` có ghi lệnh lint, typecheck, test, build, chạy app không (chỉ kiểm có hay không, KHÔNG chạy). Thiếu thì đề xuất `/devloopflow:init` ở chế độ cập nhật.

## Mẫu kết quả
```
devloopflow doctor — <ngày>
Phiên bản: đang chạy <x.y.z>, mới nhất <a.b.c>  → <OK | cần cập nhật: lệnh>
Bộ khung .devloopflow/: <đủ | thiếu: ...>
Định dạng cũ: <không có | MEMORY.md cần chuyển>
Sổ: MEMORY <n> dòng (vùng lớn nhất <m> dòng) · errors/INDEX <n> dòng · backlog tồn đọng <n> (chờ xử lý <a> · sửa một phần <b>; tổng <t> mục)  → <OK | cảnh báo: ...>
Subagent: <gọi được | LỖI: <nguyên văn>> · ghi file: <được | LỖI: <nguyên văn>> · model/agent: <hợp lệ | không>
Playwright MCP: <có | không>
Lệnh dự án: <đủ | thiếu: ...>

Việc cần làm: <danh sách việc, mỗi việc một lệnh cụ thể, hoặc "Không có">
```
Mỗi dòng ghi một trong: OK, CẢNH BÁO, LỖI, Không kiểm được, kèm lý do ngắn.

## Bất biến
- Chỉ báo; không tự sửa, không tự cập nhật plugin, không tự chạy `init`, không dọn sổ.
- Ngoại lệ ghi file duy nhất: `.devloopflow/verify/.doctor/probe.md` ở mục 5, phải xoá ngay sau khi đọc. Xoá không được thì báo path còn sót để user xoá.
- Không bịa kết quả: mục nào chưa chạy thật thì ghi "Không kiểm được".
- Không đụng git.
