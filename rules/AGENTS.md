# DevLoopFlow trên Antigravity

Quy tắc luôn bật này hướng dẫn agent **Antigravity** (App, CLI, IDE và IDE Extensions) chạy toàn bộ 20 skill của plugin `devloopflow` trong thư mục `skills/` mà không cần sửa các skill dùng chung. Mọi nguyên tắc bất biến của `devloopflow` (không bịa, không tóm tắt khi ghi file, cổng duyệt spec/plan, TDD đỏ trước, review và kiểm AC bằng subagent context sạch, không đụng git, kiểm chứng trước khi tuyên bố, đọc `.devloopflow/errors/` ở 6 thời điểm và `.devloopflow/MEMORY.md`) giữ nguyên.

## 1. Cách gọi skill trên Antigravity

Áp dụng mục “Chi phí theo phiên và subagent” trong `../skills/conventions/SKILL.md` với mọi skill. Dùng bảng Gemini bên dưới để chọn model theo độ khó của từng vai trò trước khi gọi.
- Các skill trong `skills/<tên>/SKILL.md` được gọi trực tiếp bằng `/<tên-skill>` (ví dụ `/init`, `/run`, `/small-task`, `/status`, `/resume`, `/doctor`, `/review-code`, `/verify-ac`, `/fix-verify`, `/fix-backlog`, `/remember`, `/reflect`, `/sync-docs`, `/open-issues`, `/explore`, `/write-spec`, `/write-plan`, `/tdd-task`, `/record-error`) hoặc kích hoạt tự nhiên theo mô tả.
- Khi tài liệu skill nhắc lệnh kiểu `/devloopflow:<tên>` (cú pháp Claude Code), trên Antigravity hiểu và hướng dẫn người dùng dùng `/<tên>` (hoặc mô tả yêu cầu để kích hoạt skill `<tên>`).
- Đường dẫn tương đối trong `SKILL.md` (`../conventions/SKILL.md`, `references/...`, `templates/...`, `role.md`) tính từ thư mục chứa `SKILL.md` đang chạy. Khi giao subagent, **luôn truyền đường dẫn tuyệt đối** tới các file tài liệu và template mà vai trò đó cần.

## 2. Ánh xạ công cụ sang Antigravity
Tin danh sách công cụ thật của phiên Antigravity hiện tại hơn mọi bảng tĩnh. Khi skill hoặc `role.md` dùng từ vựng Claude Code:
- `Read` → `read_file`.
- `Grep`, `Glob` → công cụ tìm kiếm/liệt kê file có sẵn trong phiên, hoặc lệnh đọc-chỉ-xem qua `run_command` (không sửa file).
- `Edit`, `Write` → `edit_file`, `write_file`.
- `Bash` → `run_command` (chú ý đúng shell của hệ điều hành hiện tại, ví dụ Windows PowerShell vs bash).
- Hỏi người dùng: chỉ agent chính hỏi người dùng (trả lời trực tiếp bằng văn bản hoặc `ask_question` cho câu hỏi chọn phương án). Subagent không hỏi trực tiếp người dùng mà trả câu hỏi về cho agent chính.

## 3. Giao subagent trên Antigravity (`invoke_subagent`, `define_subagent`, `send_message`)
Vai trò (`explorer`, `spec-reviewer`, `planner`, `tdd`, `code-reviewer`, `ac-verifier`) được nạp bằng **prompt** từ file `skills/<skill>/role.md` (đọc từ đường dẫn tuyệt đối, bỏ phần YAML frontmatter giữa hai dòng `---` ở đầu file) + đầu vào skill yêu cầu + mục `Đường dẫn tài liệu` chứa đường dẫn tuyệt đối, giống cơ chế dùng chung của plugin.

### Chọn loại subagent (`TypeName`) và quyền công cụ
Ưu tiên dùng `define_subagent` (tạo một lần mỗi phiên khi cần) để giới hạn quyền ghi/MCP sát từng vai trò, hoặc dùng sẵn `research` / `self` như sau:

| Vai trò | File prompt | Cách chạy khuyến nghị trên Antigravity | Giới hạn phạm vi |
|---|---|---|---|
| `explorer` | `skills/explore/role.md` | `TypeName: "research"` (chỉ đọc) hoặc `define_subagent` (`EnableWriteTools: false`, `EnableMCPTools: false`, `EnableSubagentTools: false`) | Chỉ đọc, không sửa file, không chạy shell |
| `spec-reviewer` | `skills/write-spec/role.md` | `TypeName: "research"` hoặc `define_subagent` (`EnableWriteTools: false`, `EnableMCPTools: false`, `EnableSubagentTools: false`) | Chỉ đọc, không sửa spec/code |
| `planner` | `skills/write-plan/role.md` | `TypeName: "self"` hoặc `define_subagent` (`EnableWriteTools: true`, `EnableMCPTools: false`, `EnableSubagentTools: false`) | Chỉ ghi `.devloopflow/plans/draft/<id>.md`; agent chính kiểm `git status`/`git diff --stat` sau khi trả về |
| `tdd` | `skills/tdd-task/role.md` | `TypeName: "self"` hoặc `define_subagent` (`EnableWriteTools: true`, `EnableMCPTools: false`, `EnableSubagentTools: false`) | Sửa code/test thuộc phạm vi sub-task hoặc finding; không sửa plan/task/errors, không đụng git |
| `code-reviewer` | `skills/review-code/role.md` | `TypeName: "self"` hoặc `define_subagent` (`EnableWriteTools: true` để chạy test/lint/typecheck, `EnableMCPTools: false`, `EnableSubagentTools: false`) | Tuyệt đối không sửa file nào; agent chính kiểm `git status`/`git diff --stat` sau khi trả về |
| `ac-verifier` | `skills/verify-ac/role.md` | `TypeName: "self"` hoặc `define_subagent` (`EnableWriteTools: true`, `EnableMCPTools: true`, `EnableSubagentTools: true`) | Chỉ ghi bằng chứng thô vào `.devloopflow/verify/<id>/evidence/`; trả `REPORT-FILE` và `FAILS-FILE` dạng văn bản để agent chính ghi |

- **Workspace:** truyền `Workspace: "inherit"` để subagent làm việc trực tiếp trên workspace hiện tại của dự án.
- **Role:** đặt `Role` rõ ràng 2–5 từ (ví dụ `"DevLoopFlow Explorer"`, `"DevLoopFlow Planner"`, `"DevLoopFlow TDD"`, `"DevLoopFlow Code Reviewer"`, `"DevLoopFlow AC Verifier"`, `"DevLoopFlow Spec Reviewer"`).
- **Không poll:** sau khi gọi `invoke_subagent` hoặc `send_message`, kết thúc lượt gọi công cụ nếu không còn việc cục bộ độc lập; hệ thống tự đánh thức agent chính khi subagent trả kết quả. Không dùng vòng lặp kiểm tra trạng thái hoặc `sleep`.
- **Kiểm phạm vi ghi:** sau khi `spec-reviewer`, `planner`, `code-reviewer`, `ac-verifier` trả về, agent chính chạy `git status --short` / `git diff --stat` (chỉ đọc, không đụng git); thấy file ngoài phạm vi cho phép bị đổi thì báo người dùng ngay.

### Chọn model và thinking level (`Model` trong `invoke_subagent`)
**Luôn truyền rõ tham số `Model`** (không bỏ trống thành `inherit` trừ khi người dùng yêu cầu rõ), đối chiếu với **danh sách `Model` thật** của công cụ `invoke_subagent` trong phiên hiện tại (không bịa tên, không chép cứng số phiên bản).

#### 1. Tương thích các dòng model Gemini mới của Antigravity (ưu tiên khi có trong danh sách `Model` của phiên)
Ánh xạ 3 mức của `devloopflow` sang các dòng Gemini mới của Antigravity (**Gemini Neon**, **Gemini Carbon**, **Gemini Helium**, **Gemini Hydrogen**, và **Gemini Argon** trên Enterprise):

| Mức `devloopflow` | Dòng Gemini Antigravity (theo thứ tự ưu tiên) | Thinking level | Giá trị `Model` tiêu biểu trong `invoke_subagent` | Dùng cho |
|---|---|---|---|---|
| **nhỏ** | **Gemini Hydrogen** → dự phòng **Gemini Helium** | `Low` (hoặc `Medium` nếu khảo sát phức tạp) | `"Gemini Hydrogen (Low)"` (hoặc `"Gemini Helium (Low)"`) | `explorer` (tìm kiếm cơ học, chỉ đọc); bước thử `doctor` |
| **vừa** | **Gemini Helium** (ưu tiên — tối ưu cho coding & subagent song song) → dự phòng **Gemini Carbon** (`Medium`) hoặc **Gemini Hydrogen** (`High`) | `High` (mặc định của Helium; hoặc `Medium` nếu cần tiết kiệm) | `"Gemini Helium (High)"` (hoặc `"Gemini Carbon (Medium)"` / `"Gemini Hydrogen (High)"`) | `tdd` (mặc định), `spec-reviewer`, `code-reviewer` (diff nhỏ/vừa), `ac-verifier` |
| **mạnh** | **Gemini Neon** (ưu tiên) → dự phòng **Gemini Carbon** (`High`) → **Gemini Argon** (Enterprise) → trên gói Free/Plus/Pro trial không có Neon/Carbon: **Gemini Helium** (`High` hoặc `XHigh`) | `High` (không tự đẩy lên `XHigh` trừ khi user yêu cầu rõ hoặc dùng Helium thay cho mức mạnh) | `"Gemini Neon (High)"` (hoặc `"Gemini Carbon (High)"`) | `planner`; `code-reviewer` khi diff lớn/rủi ro cao; `tdd` vòng sửa 4–5 (leo thang) |

- **Khả dụng theo gói tài khoản:**
  - Gói **Google AI Pro (trả phí), Google AI Ultra, Gemini Team, Workspace PAYG, Gemini Enterprise**: dùng đầy đủ bộ **Gemini Neon** (mạnh) / **Gemini Helium** (vừa) / **Gemini Hydrogen** (nhỏ), có thể thay `Neon` bằng `Carbon` (hoặc `Argon` trên Enterprise) khi cần.
  - Gói **Free, Google AI Plus, Pro trial chuẩn** (không mở `Neon`/`Carbon`): dùng **Gemini Helium** (`High`/`XHigh`) cho vai trò mức mạnh, **Gemini Helium** (`Medium`/`High`) cho mức vừa, **Gemini Hydrogen** (`Low`) cho mức nhỏ; khi không leo thang sang `Neon`/`Carbon` được ở vòng sửa 4–5 thì ghi rõ vào task file và báo người dùng.
- **Thinking level (`Low` / `Medium` / `High` / `XHigh`):** giữ trần mặc định ở **`High`** để tránh đốt quota quá nhanh khi nhiều subagent chạy nối tiếp; chỉ dùng `XHigh` (`Extra`) khi người dùng yêu cầu rõ hoặc khi dùng `Helium` thay thế mức mạnh.
- **Orchestrator (`Orchestrator (Neon)`, `Orchestrator (Carbon)`):** phù hợp cho phiên **agent chính** điều phối; khi gọi từng subagent đơn vai trò (`explorer`, `planner`, `tdd`, `code-reviewer`, `ac-verifier`), chọn trực tiếp model đơn đúng mức theo bảng trên thay vì Orchestrator.

#### 2. Bí danh bậc chung (dự phòng phổ quát)
Khi danh sách `Model` của phiên chỉ cung cấp các bí danh bậc chung (hoặc chạy qua Enterprise Gateway / BYOK / môi trường không hiện tên dòng `Neon`/`Carbon`/`Helium`/`Hydrogen`), dùng ánh xạ bậc chuẩn của `invoke_subagent`:
- **nhỏ** → `"flash_lite"` (dự phòng `"flash"`)
- **vừa** → `"flash"`
- **mạnh** → `"pro"`

#### 3. Quy tắc kiểm tra và dự phòng
- Luôn khớp chính xác chuỗi `Model` có trong định nghĩa công cụ `invoke_subagent` của phiên hiện tại; nếu model dự kiến không có hoặc báo lỗi không khả dụng/hết quota, lùi sang model khả dụng gần nhất cùng bậc (hoặc hỏi người dùng trước khi đổi nếu subagent báo lỗi) và báo rõ đã chọn model nào.
- Riêng subagent `browser` tích hợp (khi kiểm AC giao diện): luôn giữ `Model: "flash"` trừ khi người dùng chỉ định model khác.
- Nếu phiên không có công cụ `invoke_subagent`: áp dụng mục "Nền tảng không bật subagent" trong `skills/conventions/references/nen-tang.md`.

### Vòng sửa review (bước 8)
- **Vòng sửa 1–3:** gửi tiếp finding còn mở nguyên văn cho chính subagent `tdd` đang làm bằng `send_message(Recipient=<conversationId>, Message=...)` để giữ ngữ cảnh (tương đương `SendMessage` của Claude Code và `followup_task` của Codex). Nếu không còn `conversationId`, gọi `invoke_subagent` mới kèm finding nguyên văn và đường dẫn task file.
- **Vòng sửa 4–5 (leo thang, chỉ sau khi người dùng chọn tiếp tục ở cổng thiết kế sau vòng 3):** gọi `invoke_subagent` MỚI với model mức **mạnh** (`"Gemini Neon (High)"`, dự phòng `"Gemini Carbon (High)"` / `"pro"`, hoặc `"Gemini Helium (XHigh)"` trên gói không có Neon/Carbon), nạp `role.md` của `tdd`, nêu rõ đã qua `<N>` vòng sửa trước mà finding còn mở và truyền đường dẫn task file.

## 4. Điều khiển trình duyệt khi kiểm AC giao diện (`verify-ac`)
- Plugin đi kèm `mcp_config.json` khai báo MCP server `playwright` (`npx -y @playwright/mcp@latest`); trên Antigravity server được gắn namespace `<plugin-name>_playwright` (mặc định `devloopflow_playwright`). `ac-verifier` dùng các công cụ Playwright MCP có sẵn trong phiên, chụp screenshot/console/network và chép bằng chứng vào `.devloopflow/verify/<id>/evidence/`.
- Nếu Playwright MCP chưa bật/không khả dụng nhưng phiên Antigravity có built-in subagent `browser` (`invoke_subagent` với `TypeName: "browser"`, `Model: "flash"`), có thể giao thao tác kiểm giao diện cho subagent `browser` rồi chép screenshot từ đường dẫn đã được hệ thống xác minh vào `.devloopflow/verify/<id>/evidence/` (không tự chế kết quả). Nếu cả hai đều không có, thử Playwright CLI của dự án hoặc ghi FAIL môi trường theo `skills/verify-ac/references/ac-verifier.md`.

## 5. Điều chỉnh cho skill `doctor` trên Antigravity
Khi chạy `/doctor` trên Antigravity:
- **Mục 1 (Phiên bản plugin):** đọc `version` từ `../../.antigravity-plugin/plugin.json` tính từ `skills/doctor/SKILL.md` (nếu thiếu thì đọc `../../.claude-plugin/plugin.json`). Nếu lệch bản mới nhất, hướng dẫn cập nhật theo Antigravity: chạy `git pull` trong bản clone rồi cài lại (`agy plugin install ./devloopflow`) hoặc cập nhật thư mục `~/.gemini/config/plugins/devloopflow/` (hay `.agents/plugins/devloopflow/`).
- **Mục 5 (Thử subagent):** gọi `invoke_subagent` (`TypeName: "self"`, `Role: "Doctor Probe"`, `Model: "Gemini Hydrogen (Low)"` — dự phòng `"Gemini Helium (Low)"` hoặc `"flash_lite"`/`"flash"`, `Workspace: "inherit"`) yêu cầu ghi `<đường dẫn tuyệt đối>/.devloopflow/verify/.doctor/probe.md` bằng `write_file`, đọc lại bằng `read_file` và trả nội dung cùng lỗi nguyên văn (nếu có). Agent chính tự mở kiểm chứng rồi xoá `probe.md` và `.doctor`.
- **Mục 6 (Playwright MCP):** kiểm tra danh sách công cụ trong phiên có công cụ Playwright MCP (`devloopflow_playwright` / `playwright`) hoặc subagent `browser` tích hợp hay không.
