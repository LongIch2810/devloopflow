# OpenCode: giao subagent

Quy tắc chung và bảng vai trò: `nen-tang.md`. OpenCode dùng công cụ `subagent` (không phải Agent tool của Claude Code); tin danh sách công cụ thật của phiên hơn tài liệu khi mâu thuẫn.

## Cài skill
- OpenCode đọc skill từ các nguồn: thư mục trong mảng `skills` của `opencode.json`/`opencode.jsonc`, `.opencode/skills/` của dự án, `~/.config/opencode/skills/`, hoặc thư mục tương thích `.claude/skills/`, `.agents/skills/`. Mỗi thư mục `<tên>/SKILL.md` là một skill ID `<tên>` (ID lấy theo tên thư mục).
- Khuyến nghị: trỏ `skills` tới thư mục `skills` của repo devloopflow bằng đường dẫn tuyệt đối (một nguồn duy nhất, `git pull` là cập nhật):
  ```jsonc
  { "skills": ["<duong-dan-tuyet-doi>/devloopflow/skills"] }
  ```
  Nếu copy rời, copy các thư mục con của `skills/` vào `.opencode/skills/` (dự án) hoặc `~/.config/opencode/skills/` (toàn cục); phải copy đủ cả `conventions/` vì skill khác dẫn `../conventions/SKILL.md`.
- Đường dẫn tương đối trong skill (`../conventions/SKILL.md`, `references/...`, `templates/...`) tính từ thư mục chứa `SKILL.md`; base directory do OpenCode cung cấp khi nạp.
- Agent nạp skill bằng công cụ `skill` với ID đúng (ví dụ `run`, `init`, `small-task`). Người dùng có thể nhắc `@<id>` trong prompt. OpenCode không có lệnh `/devloopflow:<skill>`.

## Giao việc
- Dùng công cụ `subagent`: truyền `agent` (ID subagent), `description` ngắn và `prompt` đầy đủ. Subagent luôn chạy nền; agent chính nhận báo cáo khi subagent xong.
- Prompt gồm: nội dung file `role.md` của vai trò (đọc từ đường dẫn tuyệt đối; bỏ phần frontmatter giữa hai dòng `---` ở đầu file) + đầu vào skill yêu cầu + mục "Đường dẫn tài liệu" với đường dẫn tuyệt đối. Vai trò được nạp bằng prompt, giống Claude Code và Codex.
- Chọn `agent`:
  - Đã khai báo các subagent `dlf-*` trong `opencode.jsonc` (khuyến nghị, xem "Chọn model"): `explorer` → `dlf-explorer`; `spec-reviewer` → `dlf-spec-reviewer`; `planner` → `dlf-planner`; `tdd` → `dlf-tdd` (vòng sửa 4-5: `dlf-tdd-strong`); `code-reviewer` → `dlf-code-reviewer` (diff lớn/rủi ro: `dlf-code-reviewer-strong` nếu có); `ac-verifier` → `dlf-ac-verifier`.
  - Chưa khai báo: dùng subagent có sẵn `general` cho mọi vai trò (nó không tự gọi thêm subagent); `explorer` có thể dùng `explore` (chỉ đọc). Khi đó model là model của agent đó (hoặc model phiên nếu agent không đặt), không chọn theo vai trò được; ghi rõ giới hạn này cho user.
- Quyền: OpenCode ép quyền bằng `permissions` của từng agent (danh sách `{action, resource, effect}`, luật khớp cuối thắng; action cần: `edit`, `shell`, `subagent`, `skill`). Khuyến nghị cho agent `dlf-*`:
  - `dlf-explorer`: `edit` `*` deny, `shell` `*` deny.
  - `dlf-spec-reviewer`, `dlf-code-reviewer`: `edit` `*` deny (được chạy `shell` để đọc/chạy test, lint, typecheck theo `role.md`).
  - `dlf-planner`: `edit` `*` deny, rồi `edit` `.devloopflow/plans/draft/*` allow.
  - `dlf-ac-verifier`: `edit` `*` deny, rồi `edit` `.devloopflow/verify/*` allow (được chạy `shell` để chạy test/app).
  - `dlf-tdd`: không giới hạn thêm (cần `edit` và `shell` toàn dự án).
  Quyền bằng công cụ chỉ là lớp chặn thêm; quy ước "chỉ đọc / chỉ ghi file X" trong `role.md` vẫn giữ nguyên. Agent chính vẫn kiểm `git status`/`git diff --stat` (chỉ đọc, không đụng git) sau khi vai trò trả về; thấy file ngoài phạm vi được phép bị đổi thì báo user ngay.
- Nếu người dùng đặt `permissions` toàn cục chặn `subagent`, thêm luật cho phép `subagent` với resource `dlf-*` (hoặc `*`) cho agent chính.
- Hỏi user: chỉ agent chính hỏi user; subagent trả câu hỏi trong report (subagent OpenCode không hỏi user trực tiếp trong luồng này).

## Chọn model
- Công cụ `subagent` không nhận tham số model. Model gắn với agent, đặt trong `opencode.json`/`opencode.jsonc` (`agents.<id>.model`) hoặc file `.opencode/agents/<id>.md` (trường `model:` trong frontmatter), dạng `<provider>/<model>` hoặc `<provider>/<model>#<variant>` (ví dụ variant effort `high` nếu provider hỗ trợ).
- Khai báo 6 subagent gợi ý (mỗi agent `mode: "subagent"`, `description` ngắn, không cần `system` vì `role.md` được nạp trong prompt). Chọn model theo mức trong `nen-tang.md` và danh sách model của provider đang dùng (Claude: `haiku`/`sonnet`/`opus`; OpenAI: `luna`/`terra`/`sol`; DeepSeek: dòng `flash` với effort `#low`/`#high`/`#max` theo mức — xem `deepseek.md`):

  | Agent ID | Vai trò | Mức model | Ghi chú |
  |---|---|---|---|
  | `dlf-explorer` | explorer | nhỏ | chỉ đọc, không shell |
  | `dlf-spec-reviewer` | spec-reviewer | vừa | không sửa file |
  | `dlf-planner` | planner | mạnh | chỉ ghi `.devloopflow/plans/draft/` |
  | `dlf-tdd` | tdd | vừa | sửa code và test |
  | `dlf-code-reviewer` | code-reviewer | vừa | diff lớn/rủi ro: dùng agent mức mạnh (`dlf-code-reviewer-strong`) |
  | `dlf-ac-verifier` | ac-verifier | vừa | chỉ ghi trong `.devloopflow/verify/` |
  | `dlf-tdd-strong` | tdd (vòng sửa 4-5) | mạnh | chỉ cần khi leo thang model |

- Mẫu `opencode.jsonc` (thay `<provider>/<model ...>` bằng model thật của provider trong phiên, đúng mức; không chép cứng tên model vào tài liệu plugin):
  ```jsonc
  {
    "$schema": "https://opencode.ai/config.json",
    "skills": ["<duong-dan-tuyet-doi>/devloopflow/skills"],
    "agents": {
      "dlf-explorer": {
        "description": "devloopflow explorer (chi doc)",
        "mode": "subagent",
        "model": "<provider>/<model mức nhỏ>",
        "permissions": [
          { "action": "edit", "resource": "*", "effect": "deny" },
          { "action": "shell", "resource": "*", "effect": "deny" }
        ]
      },
      "dlf-spec-reviewer": {
        "description": "devloopflow spec-reviewer (chi doc)",
        "mode": "subagent",
        "model": "<provider>/<model mức vừa>",
        "permissions": [{ "action": "edit", "resource": "*", "effect": "deny" }]
      },
      "dlf-planner": {
        "description": "devloopflow planner",
        "mode": "subagent",
        "model": "<provider>/<model mức mạnh>",
        "permissions": [
          { "action": "edit", "resource": "*", "effect": "deny" },
          { "action": "edit", "resource": ".devloopflow/plans/draft/*", "effect": "allow" }
        ]
      },
      "dlf-tdd": {
        "description": "devloopflow tdd",
        "mode": "subagent",
        "model": "<provider>/<model mức vừa>"
      },
      "dlf-code-reviewer": {
        "description": "devloopflow code-reviewer (chi doc)",
        "mode": "subagent",
        "model": "<provider>/<model mức vừa>",
        "permissions": [{ "action": "edit", "resource": "*", "effect": "deny" }]
      },
      "dlf-ac-verifier": {
        "description": "devloopflow ac-verifier",
        "mode": "subagent",
        "model": "<provider>/<model mức vừa>",
        "permissions": [
          { "action": "edit", "resource": "*", "effect": "deny" },
          { "action": "edit", "resource": ".devloopflow/verify/*", "effect": "allow" }
        ]
      }
    }
  }
  ```
  Thêm `dlf-tdd-strong` (mức mạnh, không giới hạn quyền) khi user đồng ý sang vòng sửa 4-5; thêm `dlf-code-reviewer-strong` (mức mạnh, deny `edit`) khi review diff lớn/rủi ro. Có thể tạo agent bằng file `.opencode/agents/<id>.md` thay cho `agents` trong config (frontmatter `description`, `mode: subagent`, `model`, `permissions`).
- Nếu chưa cấu hình agent riêng: dùng `general`, model lấy theo agent `general` đã cấu hình hoặc model phiên; khi đó không đổi model theo vai trò và không leo thang được — ghi "không leo thang được model: chưa cấu hình subagent dlf-* trong OpenCode" vào task và báo user.

## Vòng sửa 1-3 và gửi tiếp
- `subagent` trả về `sessionID`. Gửi tiếp cho chính subagent đang sửa: gọi lại `subagent` với cùng `agent` và `sessionID` đó, kèm finding còn mở nguyên văn để nó giữ ngữ cảnh.
- Không có `sessionID` (hoặc phiên đã mất): giao subagent mới cùng vai trò, kèm finding còn mở và path task file (có lịch sử các vòng sửa trước).
- Vòng sửa 4-5 (leo thang): giao subagent MỚI `dlf-tdd-strong` (mức mạnh) kèm câu "đã có <N> vòng sửa trước mà finding còn mở; bạn nhận việc này" và path task file.

## MCP Playwright
- Khai báo trong `opencode.jsonc` (config toàn cục hoặc của dự án):
  ```jsonc
  {
    "mcp": {
      "servers": {
        "playwright": {
          "type": "local",
          "command": ["npx", "-y", "@playwright/mcp@latest"]
        }
      }
    }
  }
  ```
- OpenCode đặt tên công cụ MCP là `<server>_<tool>` (ví dụ `playwright_navigate`, `playwright_take_screenshot`) hoặc gọi qua `execute`/Code Mode trong namespace `playwright`; tên cụ thể tuỳ phiên bản OpenCode, tin danh sách công cụ thật của phiên. `ac-verifier` dùng công cụ trình duyệt có sẵn trong phiên; không thấy thì làm theo `verify-ac/references/ac-verifier.md` (Playwright CLI của dự án, không có thì FAIL môi trường).
- Thư mục `.playwright-mcp/` Playwright MCP tạo ở gốc dự án nên được thêm vào `.gitignore` của dự án.

## Kiểm tra lại sau khi cài
- `opencode debug agents`: thấy các agent `dlf-*` và model đã gán.
- `opencode debug config`: thấy `skills`, `agents`, `mcp` đã nạp.
- Trong phiên OpenCode: danh sách skill có đủ 20 skill của plugin (ID đúng tên thư mục, ví dụ `run`, `conventions`, `small-task`).
