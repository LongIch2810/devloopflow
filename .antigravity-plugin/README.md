# DevLoopFlow cho Google Antigravity

Plugin quy trình phát triển phần mềm có cổng duyệt spec/plan, TDD theo sub-task, code review, kiểm AC có bằng chứng và sổ lỗi `.devloopflow/errors/` — chạy nguyên bản trên **Antigravity App**, **Antigravity CLI (`agy`)**, **Antigravity IDE** và các IDE extension.

## Thành phần Antigravity đi kèm

- **Manifest:** `.antigravity-plugin/plugin.json` (tương thích schema `https://antigravity.google/schemas/v1/plugin.json`, không xung đột với `.claude-plugin/` hay `.codex-plugin/`).
- **20 Skills:** nạp trực tiếp từ `skills/<tên-skill>/SKILL.md` (dùng chung một nguồn với Claude Code, Codex và OpenCode).
- **Quy tắc nền tảng luôn bật:** `rules/AGENTS.md` — tự động ánh xạ công cụ, subagent (`invoke_subagent`, `define_subagent`, `send_message`), các dòng model Gemini mới của Antigravity (**Gemini Neon**, **Gemini Carbon**, **Gemini Helium**, **Gemini Hydrogen**, dự phòng `flash_lite` / `flash` / `pro`), Playwright MCP và `doctor` sang Antigravity.
- **MCP Server:** `mcp_config.json` khai báo `@playwright/mcp@latest` (namespace `devloopflow_playwright`) phục vụ kiểm AC giao diện.
- **Logo:** `assets/logo.svg`.

## Ánh xạ model Gemini mới trên Antigravity

| Mức `devloopflow` | Dòng Gemini Antigravity | Thinking level | Dự phòng (bí danh chung) | Vai trò mặc định |
|---|---|---|---|---|
| **mạnh** | **Gemini Neon** (dự phòng **Gemini Carbon**, hoặc **Gemini Helium** `High`/`XHigh` trên gói Free/Plus) | `High` | `pro` | `planner`, `code-reviewer` (diff lớn/rủi ro), `tdd` vòng sửa 4–5 |
| **vừa** | **Gemini Helium** (dự phòng **Gemini Carbon** `Medium` / **Gemini Hydrogen** `High`) | `High` | `flash` | `tdd`, `spec-reviewer`, `code-reviewer` (mặc định), `ac-verifier` |
| **nhỏ** | **Gemini Hydrogen** (dự phòng **Gemini Helium** `Low`) | `Low` | `flash_lite` | `explorer`, bước thử `doctor` |

Agent chính có thể chạy bằng **Orchestrator** (`Orchestrator (Neon)` / `Orchestrator (Carbon)`) hoặc **Gemini Neon**; các subagent tự chọn đúng model đơn theo bậc trong danh sách model thật của phiên.

## Cài đặt

### Cách 1: Antigravity CLI (`agy`)

```bash
# Cài từ thư mục repo local
agy plugin install /duong/dan/toi/devloopflow

# Hoặc cài trực tiếp từ GitHub
agy plugin install https://github.com/LongIch2810/devloopflow

# Kiểm tra plugin và các thành phần đã nạp
agy plugin list
```

### Cách 2: Toàn cục (Antigravity App / IDE — dùng cho mọi dự án)

Clone hoặc sao chép repo vào thư mục plugin toàn cục của Antigravity:

- **macOS / Linux:** `~/.gemini/config/plugins/devloopflow/`
- **Windows:** `%USERPROFILE%\.gemini\config\plugins\devloopflow\`

```bash
git clone https://github.com/LongIch2810/devloopflow.git ~/.gemini/config/plugins/devloopflow
```

### Cách 3: Theo từng dự án (Workspace)

Sao chép vào `<du-an>/.agents/plugins/devloopflow/`, hoặc trỏ qua `<du-an>/.agents/plugins.json`:

```json
{
  "entries": [
    {
      "path": "/duong/dan/toi/thu-muc-chua-devloopflow",
      "include_only": ["devloopflow"]
    }
  ]
}
```

## Cập nhật

- Nếu cài qua CLI từ Git/local: cập nhật repo (`git pull`) rồi chạy lại `agy plugin install /duong/dan/toi/devloopflow`.
- Nếu clone trực tiếp vào `~/.gemini/config/plugins/devloopflow/`: chạy `git pull` trong thư mục đó.
- Sau khi cập nhật, chạy `/doctor` để xác nhận phiên bản, subagent và MCP Playwright hoạt động bình thường.

## Cách dùng nhanh

Trong chat Antigravity, gọi trực tiếp bằng slash command `/<tên-skill>` hoặc mô tả yêu cầu bằng tiếng Việt:

- `/init` — khảo sát dự án, tạo `.devloopflow/devloopflow.md` và bộ khung `.devloopflow/`.
- `/run <mô tả task>` — chạy toàn bộ quy trình (khám phá → làm rõ → spec → plan → duyệt → TDD → kiểm tra → review → kiểm AC → cập nhật docs → ghi kinh nghiệm).
- `/small-task <mô tả>` — quy trình rút gọn cho thay đổi nhỏ, ít rủi ro.
- `/status` / `/resume` — xem trạng thái hoặc làm tiếp task đang dở.
- `/doctor` — kiểm tra môi trường, phiên bản, subagent và Playwright MCP.
- `/remember <điều cần nhớ>` — lưu nhanh quy tắc vào `.devloopflow/MEMORY.md`.

## Kiểm tra hợp lệ plugin (cho người phát triển)

Vì repo hỗ trợ nhiều nền tảng (có `.mcp.json` cho Codex và `.claude-plugin/` cho Claude Code), hãy chạy:

```bash
agy plugin validate ./devloopflow
```

Cảnh báo về `.mcp.json` bị Antigravity bỏ qua là hành vi dự kiến ở repo đa nền tảng (Antigravity dùng `mcp_config.json`).
