# devloopflow

Plugin quy trình phát triển phần mềm cho **Claude Code**, **Codex**, **OpenCode** và **Antigravity**; dùng được với các dòng model **Claude**, **OpenAI**, **DeepSeek** và **Gemini** (Antigravity). Dùng từng skill rời, hoặc chạy cả chuỗi bằng một lệnh. Nội dung tiếng Việt.

Flow đầy đủ: khám phá → làm rõ → **spec (user duyệt spec)** → plan → **cổng duyệt (user phải nói rõ "duyệt")** → TDD theo sub-task → kiểm tra toàn bộ → code review (tối đa 5 vòng sửa) → kiểm AC có bằng chứng (chạy một lần; FAIL thì bạn sửa rồi gọi verify-ac chạy lại riêng; mọi AC phải PASS mới đóng) → **cập nhật tài liệu liên quan (bạn duyệt từng chỗ)** → **ghi kinh nghiệm vào `MEMORY.md`** → đóng task. Mọi lỗi đã sửa được ghi vào `.devloopflow/errors/` và được đọc lại ở 6 thời điểm để không lặp.

## Skill

| Skill | Dùng rời để | Là bước nào của `run` |
|---|---|---|
| `init` | Khảo sát dự án thật, tạo `.devloopflow/devloopflow.md` (và `AGENTS.md`, `CLAUDE.md` nếu chưa có) | Chạy một lần trước bước 1 |
| `run` | Chạy toàn bộ flow | Điều phối |
| `status` | Xem task đang ở bước nào, đang chờ gì, và lệnh để làm tiếp (chỉ đọc, không sửa gì) | Chạy rời, bất kỳ lúc nào |
| `resume` | Xem trạng thái rồi làm tiếp luôn task đang dở từ đúng chỗ dừng | Chạy rời, sau khi dừng giữa chừng |
| `open-issues` | Liệt kê và đếm lỗi tồn đọng chưa giải quyết trong các sổ (backlog, FAIL mở, Critical/High/Medium còn mở); chỉ đọc | Chạy rời, bất kỳ lúc nào |
| `doctor` | Kiểm môi trường: phiên bản plugin so với bản mới nhất, bộ khung `.devloopflow/`, sổ nào đang phình, giao thử subagent để biết có gọi và ghi được file không, Playwright MCP; chỉ báo, không tự sửa | Sau khi cài hoặc cập nhật, hoặc khi subagent báo không ghi được file |
| `small-task` | Làm một thay đổi nhỏ, rõ, ít rủi ro với quy trình rút gọn (bỏ spec và `explorer`, plan một sub-task, review một vòng sửa) nhưng giữ chốt chặn lõi: bạn duyệt plan, test đỏ trước, kiểm AC có bằng chứng | Chạy rời thay cho `run` khi việc nhỏ |
| `sync-docs` | Sau task: tự cập nhật `.devloopflow/devloopflow.md` (báo lại chỗ đã sửa), và tìm câu lỗi thời trong `AGENTS.md`, `CLAUDE.md`, README, `docs/`; đề xuất sửa kèm bằng chứng, chỉ ghi chỗ bạn duyệt | 10b |
| `remember` | Dặn nhanh plugin một điều cần nhớ, không cần task: `/devloopflow:remember <điều cần nhớ>`; lời bạn lưu nguyên văn vào `.devloopflow/MEMORY.md` | Bất kỳ lúc nào |
| `reflect` | Sau task: ghi kinh nghiệm (hay quên, đã học, ý của bạn, quy trình) vào `.devloopflow/MEMORY.md` để lần sau tiến bộ hơn. Nhận thêm ghi chú của bạn (điều bạn muốn plugin nhớ), kể cả không gắn task | 10c |
| `explore` | Khảo sát tài liệu và code cho một task | 1 |
| `write-spec` | Viết spec thiết kế (làm cái gì, vì sao) vào `.devloopflow/specs/`, chờ bạn duyệt trước khi viết plan (chuyển thể từ brainstorming của superpowers) | 2b |
| `write-plan` | Làm rõ yêu cầu và viết plan chi tiết | 2, 3 |
| `tdd-task` | Làm một sub-task, hoặc fix lỗi/finding, bằng TDD kỷ luật superpowers: không code production khi chưa có test đỏ (Red → Xác minh Red → Green → Xác minh Green → Refactor); có bug thì viết test tái hiện đỏ trước | 6 (và 8, 9 khi fix finding) |
| `review-code` | Review độc lập, tối đa 5 vòng sửa (vòng 4-5 leo thang model) | 8 |
| `verify-ac` | Nghiệm thu từng AC bằng chứng cứ thật | 9 |
| `fix-verify` | Sửa các FAIL còn mở của `verify-ac` (đọc `fails.md`, giao `tdd` một lần, ghi `errors/`); rồi tự kiểm lại một lần (bỏ bằng `không kiểm lại`) | 9 (khi có FAIL) |
| `fix-backlog` | Xử lý các lỗi nhẹ (Low, Very Low) trong `.devloopflow/review/backlog.md`: giao `tdd` một lần, ghi `errors/`, cập nhật trạng thái | Chạy rời, sau khi đóng task |
| `record-error` | Ghi lỗi đã sửa vào `.devloopflow/errors/` | 8, 9, 10 |
| `conventions` | (nền tảng) quy tắc ghi chép, thư mục, .devloopflow/errors/, cách giao subagent | mọi bước |

Gọi trên Claude Code: `/devloopflow:run <mô tả task>`, `/devloopflow:write-plan ...`, `/devloopflow:review-code ...`. Tiếp tục task dở: `/devloopflow:run <id trong .devloopflow/tasks/active/>`.

Trên Codex: gọi skill theo cách Codex gọi skill của plugin (xem cách cài bên dưới). Trên OpenCode: gọi skill bằng tên ID, ví dụ `@run <mô tả task>`, `@init`, `@small-task <mô tả>` (hoặc yêu cầu OpenCode dùng skill `run`/`init`/...); OpenCode không có lệnh `/devloopflow:<skill>`. Trên Antigravity: gọi trực tiếp bằng `/<tên-skill>`, ví dụ `/init`, `/run <mô tả task>`, `/small-task <mô tả>`, `/doctor` (hoặc mô tả tự nhiên để kích hoạt skill).

## Subagent

`explorer`, `spec-reviewer`, `planner`, `tdd`, `code-reviewer`, `ac-verifier`. Prompt của từng vai trò nằm ở `skills/<skill>/role.md` (nguồn duy nhất, dùng được trên mọi nền tảng). Cả Claude Code, Codex và OpenCode giao việc bằng cách nạp nội dung `role.md` vào prompt của subagent; plugin không có thư mục `agents/` cho Claude Code/Codex. Trên OpenCode, khai báo thêm các subagent `dlf-*` (mỗi vai trò một agent, mang model theo mức và quyền) trong `opencode.jsonc` theo `skills/conventions/references/opencode.md`; chưa khai báo thì dùng subagent có sẵn `general`/`explore`.

Plugin hỗ trợ Claude Code, Codex, OpenCode và Antigravity; dùng được với model Claude, OpenAI, DeepSeek và Gemini (Antigravity). Cách giao subagent và chọn model: `skills/conventions/references/nen-tang.md` (chung, bảng mức model), `claude-code.md`, `codex.md`, `opencode.md`, `deepseek.md`, và `rules/AGENTS.md` (quy tắc luôn bật cho Antigravity: ánh xạ `invoke_subagent` / `define_subagent` / `send_message`, các dòng Gemini mới của Antigravity và `doctor`). Codex hiện bật multi-agent theo mặc định (không cần `multi_agent = true`); nếu phiên không có `spawn_agent`, cập nhật Codex CLI rồi mở phiên mới. OpenCode dùng công cụ `subagent`. DeepSeek không có CLI riêng: dùng DeepSeek như model provider qua Claude Code, Codex hoặc OpenCode (xem `deepseek.md`).

Tên model trong tài liệu là **tên mức/dòng model** (không chép cứng model ID có số phiên bản); khi gọi, chọn model ID thật của đúng dòng đó trong danh sách model của phiên:

| Mức | Claude Code | Codex | DeepSeek | Antigravity (Gemini) |
|---|---|---|---|---|
| mạnh | `opus` | `sol` | `flash` (effort `max`) | `Gemini Neon` (`High`, dự phòng `Carbon` / `pro`; gói Free/Plus: `Helium` `High`/`XHigh`) |
| vừa | `sonnet` | `terra` | `flash` (effort `high`) | `Gemini Helium` (`High`, dự phòng `Carbon` `Medium` / `Hydrogen` `High` / `flash`) |
| nhỏ | `haiku` | `luna` | `flash` (effort `low`) | `Gemini Hydrogen` (`Low`, dự phòng `Helium` `Low` / `flash_lite`) |

Với DeepSeek: dùng dòng `flash` (bản mới nhất) cho cả ba mức, phân biệt bằng effort `low`/`high`/`max`; `pro` là dòng cũ hơn, yếu hơn ở coding/agent và đắt hơn nên không dùng mặc định (xem `skills/conventions/references/deepseek.md`). Với Antigravity: agent chính có thể chạy bằng `Orchestrator` (`Orchestrator (Neon)` / `Orchestrator (Carbon)`) hoặc `Gemini Neon`, còn các subagent đơn vai trò chọn trực tiếp model đơn đúng mức trong danh sách model thật của phiên (chi tiết: `rules/AGENTS.md` và `.antigravity-plugin/README.md`).

## Điều khiển trình duyệt (MCP Playwright)

Plugin kèm sẵn MCP server `@playwright/mcp`: Claude Code khai báo trong manifest plugin, Codex lấy cấu hình từ `.mcp.json`, Antigravity lấy cấu hình từ `mcp_config.json` (namespace `devloopflow_playwright`, có thể dùng kèm subagent `browser` tích hợp khi Playwright MCP chưa bật). Với OpenCode, khai báo trong `opencode.jsonc` (config toàn cục `~/.config/opencode/opencode.jsonc` hoặc của dự án):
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
Cài xong, cả ba nền tảng đều có công cụ điều khiển trình duyệt, và `ac-verifier` dùng chúng để kiểm AC giao diện (mở app, thao tác, chụp screenshot, đọc console/network) rồi lưu bằng chứng vào `.devloopflow/verify/<id>/evidence/`. Yêu cầu: máy có Node.js (`npx`); lần đầu Playwright có thể cần tải trình duyệt (`npx playwright install chromium`). Thư mục `.playwright-mcp/` Playwright MCP tạo ở gốc dự án nên được thêm vào `.gitignore` của dự án. Không muốn dùng thì tắt server `playwright` trong phần MCP của nền tảng. Plugin khai báo `@playwright/mcp@latest` (luôn lấy bản mới nhất); muốn cố định phiên bản thì thay trong manifest/config của nền tảng.

## Cấu hình theo dự án

Sau khi cài, chạy `/devloopflow:init` trong dự án (OpenCode: `@init`): skill khảo sát dự án thật (stack, cấu trúc, module, dữ liệu/API, lệnh, test, quy ước) rồi tạo `.devloopflow/devloopflow.md` (cấu hình quy trình: lệnh đầy đủ, cách kiểm AC, cách viết test, chỗ rủi ro, bản đồ tài liệu nguồn), và tạo `AGENTS.md`, `CLAUDE.md` nếu dự án chưa có (file đã có thì không đụng). Mẫu: `skills/conventions/templates/devloopflow.md`. Plugin không lưu trạng thái; mọi thứ plugin sinh ra nằm trong thư mục `.devloopflow/` của từng dự án (`init` tạo sẵn đủ bộ khung, xem `skills/init/SKILL.md`): `specs/` (spec thiết kế, nháp và đã duyệt), `plans/` (draft, active, completed), `devloopflow.md` (cấu hình quy trình do `init` tạo), `approved/` (bản plan đã duyệt), `tasks/` (active, completed), `errors/`, `verify/` (`report-<n>.md` và `fails.md` được commit; thư mục `evidence/` bên trong bị `.gitignore` chặn). `review/` là thư mục riêng của `review-code`, hiện có `backlog.md` ghi các lỗi nhẹ (Low, Very Low) bạn chọn xử lý sau (được commit). `.devloopflow/.gitignore` (do `init` tạo) chặn `verify/*/evidence/` không cho đưa lên git. Ngoài thư mục đó plugin chỉ tạo `AGENTS.md`/`CLAUDE.md` nếu dự án chưa có.

## Cài đặt

Claude Code:
```
/plugin marketplace add LongIch2810/devloopflow
/plugin install devloopflow@devloopflow-dev
```
Thử từ thư mục local: `/plugin marketplace add /duong/dan/toi/devloopflow`.

Codex CLI (xem [hướng dẫn plugin của OpenAI](https://developers.openai.com/plugins/build/plugins)):
```sh
codex plugin marketplace add LongIch2810/devloopflow
codex plugin add devloopflow@devloopflow-dev
codex plugin list
```
Thử từ thư mục local: `codex plugin marketplace add /duong/dan/toi/devloopflow`, rồi chạy hai lệnh cuối ở trên. Mở phiên Codex mới sau khi cài. Marketplace của repo nằm ở `.agents/plugins/marketplace.json`; manifest plugin nằm ở `.codex-plugin/plugin.json`.

DevLoopFlow áp dụng [quy tắc tiết kiệm token và kiểm chứng chất lượng](skills/conventions/references/chi-phi-token.md) trên mọi nền tảng. Trên Codex, [bảng model và effort](skills/conventions/references/codex.md) dùng Luna cho khám phá cơ học, Terra cho kiểm giao diện hoặc bản sửa hẹp có test rõ, Sol cho coding thường lệ và review, Astra cho bước phức tạp đã duyệt. [Nguồn và kiểm chứng trên test hồi quy](skills/conventions/references/kiem-chung-model-codex.md) giải thích cách chọn và khi nào tăng effort. `.codex/config.toml` của checkout này đặt Terra/Medium làm dự phòng cho lời gọi thiếu model.

OpenCode (skill đọc từ đường dẫn cấu hình, không cài qua marketplace):
1. Có bản repo devloopflow trên máy (clone hoặc tải về).
2. Thêm vào `opencode.jsonc` (toàn cục `~/.config/opencode/opencode.jsonc` hoặc của dự án) đường dẫn tuyệt đối tới thư mục `skills` của repo, các subagent `dlf-*` (mỗi vai trò một agent, model chọn theo mức) và MCP Playwright. Ví dụ tối thiểu:
```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["/duong/dan/toi/devloopflow/skills"],
  "agents": {
    "dlf-explorer": {
      "mode": "subagent",
      "model": "<provider>/<model mức nhỏ>",
      "permissions": [
        { "action": "edit", "resource": "*", "effect": "deny" },
        { "action": "shell", "resource": "*", "effect": "deny" }
      ]
    },
    "dlf-spec-reviewer": {
      "mode": "subagent",
      "model": "<provider>/<model mức vừa>",
      "permissions": [{ "action": "edit", "resource": "*", "effect": "deny" }]
    },
    "dlf-planner": {
      "mode": "subagent",
      "model": "<provider>/<model mức mạnh>",
      "permissions": [
        { "action": "edit", "resource": "*", "effect": "deny" },
        { "action": "edit", "resource": ".devloopflow/plans/draft/*", "effect": "allow" }
      ]
    },
    "dlf-tdd": { "mode": "subagent", "model": "<provider>/<model mức vừa>" },
    "dlf-code-reviewer": {
      "mode": "subagent",
      "model": "<provider>/<model mức vừa>",
      "permissions": [{ "action": "edit", "resource": "*", "effect": "deny" }]
    },
    "dlf-ac-verifier": {
      "mode": "subagent",
      "model": "<provider>/<model mức vừa>",
      "permissions": [
        { "action": "edit", "resource": "*", "effect": "deny" },
        { "action": "edit", "resource": ".devloopflow/verify/*", "effect": "allow" }
      ]
    }
  },
  "mcp": {
    "servers": {
      "playwright": { "type": "local", "command": ["npx", "-y", "@playwright/mcp@latest"] }
    }
  }
}
```
   Thay `<provider>/<model ...>` bằng model thật của provider đang dùng (Claude/OpenAI/DeepSeek) theo mức trong bảng trên; thêm `dlf-tdd-strong` (mức mạnh) khi cần leo thang model vòng sửa 4-5, `dlf-code-reviewer-strong` khi review diff lớn/rủi ro. Chi tiết (quyền, `sessionID`, agent bằng file `.opencode/agents/`, cách nạp skill): `skills/conventions/references/opencode.md`. Có thể thay cách trỏ `skills` bằng copy các thư mục con của `skills/` (gồm cả `conventions/`) vào `.opencode/skills/` hoặc `~/.config/opencode/skills/`. Kiểm tra lại: `opencode debug agents`, `opencode debug config`.

Antigravity (App, CLI `agy`, IDE và IDE Extensions — manifest nằm ở `.antigravity-plugin/plugin.json`, quy tắc nền tảng luôn bật ở `rules/AGENTS.md`, MCP Playwright ở `mcp_config.json`, chi tiết ở `.antigravity-plugin/README.md`):
- **Antigravity CLI:**
  ```sh
  agy plugin install https://github.com/LongIch2810/devloopflow
  agy plugin list
  ```
  Thử từ thư mục local: `agy plugin install /duong/dan/toi/devloopflow`.
- **Toàn cục (Antigravity App / IDE — dùng cho mọi dự án):** clone hoặc copy repo vào `~/.gemini/config/plugins/devloopflow/` (Windows: `%USERPROFILE%\.gemini\config\plugins\devloopflow\`).
- **Theo từng dự án (Workspace):** copy vào `<du-an>/.agents/plugins/devloopflow/` hoặc khai báo trong `<du-an>/.agents/plugins.json`.

## Cập nhật lên bản mới

Claude Code:
```
/plugin marketplace update devloopflow-dev
/plugin update devloopflow@devloopflow-dev
/reload-plugins
```
Lệnh đầu kéo bản mới của marketplace, lệnh hai cập nhật plugin, lệnh ba nạp lại trong phiên đang mở (hoặc mở phiên mới).

Codex CLI:
```sh
codex plugin marketplace upgrade devloopflow-dev
codex plugin add devloopflow@devloopflow-dev
```
Lệnh đầu làm mới bản marketplace lấy từ Git, lệnh hai cài lại plugin từ bản mới. Mở phiên Codex mới sau khi cập nhật. Codex chưa có lệnh `plugin update` riêng; muốn gỡ sạch rồi cài lại thì chạy `codex plugin remove devloopflow@devloopflow-dev` trước.

OpenCode: cập nhật bản repo nguồn (`git pull`), rồi nạp lại config/khởi động lại phiên; nếu đã copy skill vào `.opencode/skills/` thì copy lại bản mới (nhớ copy cả `conventions/`).

Antigravity: nếu cài qua CLI thì chạy lại `agy plugin install https://github.com/LongIch2810/devloopflow` (hoặc `git pull` bản clone rồi `agy plugin install /duong/dan/toi/devloopflow`); nếu clone trực tiếp vào `~/.gemini/config/plugins/devloopflow/` thì chạy `git pull` trong thư mục đó.

Sau khi cập nhật, chạy `/devloopflow:doctor` để xác nhận đang ở đúng phiên bản và môi trường chạy được (kể cả việc giao thử subagent). Plugin cài từ marketplace nhận bản mới theo số version, nên một thay đổi chưa nâng version sẽ chưa tới máy bạn.

## Cách dùng

Ví dụ lệnh bên dưới viết theo Claude Code (`/devloopflow:<skill>`). Trên Codex gọi skill theo cách Codex gọi skill của plugin. Trên OpenCode gọi skill bằng tên ID, ví dụ `@init`, `@run <mô tả task>`, `@small-task <mô tả>`, `@status` (hoặc yêu cầu dùng skill `<tên>`). Trên Antigravity gọi trực tiếp bằng `/<skill>`, ví dụ `/init`, `/run <mô tả task>`, `/small-task <mô tả>`, `/status`, `/doctor`.

### 1. Một lần cho mỗi dự án: `init`

Mở dự án cần làm việc rồi chạy:
```
/devloopflow:init
```
Skill khảo sát dự án thật (stack, cấu trúc, module, lệnh test/lint/build, quy ước) rồi tạo:
- `.devloopflow/devloopflow.md`: cấu hình riêng cho quy trình (lệnh đầy đủ, cách kiểm AC, cách viết test, chỗ rủi ro, bản đồ tài liệu nguồn). Phần giới thiệu chung (dự án làm gì, stack, cấu trúc) nằm ở `AGENTS.md`/`CLAUDE.md`, file này chỉ trỏ tới. **Đọc lại file này và sửa nếu có chỗ sai**, vì mọi bước sau dựa vào nó.
- Bộ khung thư mục `.devloopflow/` (specs, plans, tasks, errors, verify, review).
- `AGENTS.md` và `CLAUDE.md` ở gốc, nhưng chỉ khi dự án chưa có (nội dung ngắn sinh từ kết quả khảo sát). File đã có thì không bị đụng.

Dự án đổi nhiều (thêm module, đổi lệnh test) thì chạy lại `/devloopflow:init`; nó chỉ bổ sung và cập nhật, không ghi đè.

### 2. Làm một task: `run`

```
/devloopflow:run Thêm chức năng đăng nhập bằng email, khoá tài khoản sau 5 lần sai
```
Thay đổi NHỎ, rõ (không quá 2 file nguồn, không đổi API công khai, dữ liệu, quyền, bảo mật hay dependency, không quá 3 AC): dùng lệnh riêng `/devloopflow:small-task <mô tả>`, ví dụ `/devloopflow:small-task đổi thông báo lỗi đăng nhập`, thay vì `run`. Nó bỏ spec và bước giao `explorer`, plan chỉ một sub-task và ghi "Không áp dụng" ở các mục thiết kế, dữ liệu, API, rủi ro, review chỉ một vòng sửa. Các chốt chặn lõi vẫn giữ: bạn vẫn phải duyệt plan, test đỏ trước khi code, kiểm AC có bằng chứng. Plugin không tự chuyển việc sang `small-task`, và sẽ dừng hỏi bạn nếu việc hoá ra lớn hơn (khi đó dùng `run`).
`run` đi qua các bước dưới đây. Cột bên phải là việc **bạn** phải làm. Ở những chỗ ghi "dừng", plugin không tự đi tiếp.

| Bước | Plugin làm gì | Bạn làm gì |
|---|---|---|
| 1. Khám phá | Đọc tài liệu và code liên quan, tìm lỗi cũ trong `errors/` | Không cần làm gì |
| 2. Làm rõ | Hỏi các điểm mơ hồ, mỗi câu kèm đề xuất | Trả lời |
| 2b. Spec | Viết spec (làm cái gì, vì sao, không làm gì) vào `.devloopflow/specs/<id>.md`; một subagent đọc thử | **Đọc spec, góp ý, rồi nói rõ "duyệt spec"**. Dừng ở đây |
| 3. Plan | `planner` viết plan chi tiết: sub-task, AC đo được, test cho từng AC | Không cần làm gì |
| 4. Duyệt plan | Trình plan | **Đọc kỹ plan (đây là lớp review chính), rồi nói rõ "duyệt"**. Khen hay im lặng không tính là duyệt. Dừng ở đây |
| 6. TDD | `tdd` làm từng sub-task: viết test đỏ trước, rồi mới code | Chỉ can thiệp khi plugin dừng và hỏi |
| 7. Kiểm tra | Chạy lint, typecheck, test, build | Không cần làm gì |
| 8. Review | `code-reviewer` đọc độc lập; lỗi Critical/High/Medium bị sửa lại bằng TDD (Critical sửa trước và báo bạn ngay), tối đa 5 vòng; Low/Very Low ghi thẳng vào backlog kèm phạm vi ảnh hưởng khi sửa | Quyết khi plugin dừng ở vòng sửa 3 hoặc hết 5 vòng |
| 9. Kiểm AC | `ac-verifier` chạy app thật, đối chiếu từng AC với plan, spec và tài liệu dự án; ghi bằng chứng thô vào `evidence/`, còn `report-<n>.md` và `fails.md` do agent chính ghi từ output của nó (Claude Code không cho subagent ghi file báo cáo) | Khi báo FAIL: xem phần "Khi kiểm AC báo FAIL" bên dưới |
| 10. Đóng task | Cập nhật tài liệu, ghi kinh nghiệm, đóng task, rồi in tóm tắt `git status` (chỉ đọc) để bạn tự commit; lỗi nhẹ (Low, Very Low) đã nằm sẵn trong backlog | Duyệt sửa tài liệu; xử lý lỗi nhẹ sau bằng `fix-backlog` |
| 10b. Cập nhật tài liệu | Tự cập nhật `devloopflow.md` rồi báo lại; soát `AGENTS.md`, `CLAUDE.md`, README, `docs/` xem câu nào bị task làm lỗi thời, đề xuất sửa kèm bằng chứng | **Duyệt hoặc từ chối từng chỗ của tài liệu dự án.** Chưa duyệt thì không sửa các file đó. `devloopflow.md` đã được sửa, bạn bảo hoàn lại nếu sai |
| 10c. Ghi kinh nghiệm | Hỏi bạn có điều gì muốn plugin nhớ không, ghi bài học của task vào `.devloopflow/MEMORY.md`, rồi chuyển task sang `completed` | Nói điều bạn muốn nhớ (hoặc "không"); xem các mục vừa ghi, bảo bỏ hoặc sửa nếu sai ý |

Việc nhỏ và rõ ràng (đổi một giá trị, sửa một lỗi đã có test tái hiện): nói "bỏ qua spec" ở bước 2b để đi thẳng sang plan. Plugin không tự bỏ qua spec.

### 3. Khi nào plugin dừng và hỏi bạn

Plugin dừng, báo lý do rồi chờ bạn quyết trong các trường hợp:
- Cần làm rõ yêu cầu, hoặc spec và plan chưa được bạn duyệt.
- Plan sai hoặc thiếu khi đang code. Bạn đồng ý hướng sửa thì `planner` cập nhật plan, bạn duyệt lại, và bộ đếm vòng sửa bắt đầu lại.
- Sửa review không xong sau 3 vòng (thường nghĩa là thiết kế sai), hoặc hết 5 vòng mà còn lỗi Critical/High/Medium.
- Cùng một lỗi đã sửa đúng rồi lại xuất hiện lần nữa.
- Test tái hiện của một lỗi xanh ngay (finding có thể sai, hoặc test chưa đúng).
- Kiểm AC báo FAIL hoặc "Lệch tài liệu" (plan khác tài liệu dự án; plugin không tự chọn bên nào đúng).
- Không chạy được test hoặc app.

Khi dừng, task nằm ở `.devloopflow/tasks/active/<id>.md` với `status: blocked`, kèm lý do và đề xuất.

### 4. Xem đang ở đâu (`status`) và tiếp tục task dở (`resume`)

Hai lệnh khác nhau:
- `/devloopflow:status`: **chỉ xem** task đang ở đâu, không làm gì thêm.
- `/devloopflow:resume`: xem trạng thái **rồi làm tiếp luôn** từ đúng chỗ dừng.

**Chỉ xem:** quay lại sau khi dừng giữa chừng và không nhớ task đang ở bước nào thì chạy:
```
/devloopflow:status
```
Không truyền gì thì nó liệt kê mọi task đang dở: id, trạng thái, bước hiện tại, đang chờ gì. Muốn xem chi tiết một task:
```
/devloopflow:status 20260315-dang-nhap-email
```
Kết quả gồm bước hiện tại, phần đã xong, ai đang chờ làm gì (ví dụ "chờ bạn duyệt spec", "còn 2 FAIL mở"), lý do dừng nếu task bị `blocked`, và lệnh cụ thể để làm tiếp. `status` chỉ đọc, không sửa file nào và không tự tiếp tục task.

**Xem rồi làm tiếp:** task có id dạng `YYYYMMDD-<tên-ngắn>`, tên file nằm trong `.devloopflow/tasks/active/`. Tiếp tục bằng:
```
/devloopflow:resume 20260315-dang-nhap-email
```
Bỏ trống id thì dùng task đang dở duy nhất, hoặc hỏi bạn chọn nếu có nhiều task. Resume in trạng thái như `status`, rồi đi tiếp từ đúng chỗ dừng theo flow của `run`. Ví dụ: đang chờ duyệt spec thì trình lại spec và chờ bạn nói "duyệt"; đang ở bước TDD thì làm tiếp từ sub-task chưa xong; task bị `blocked` thì trình lý do và hỏi bạn quyết, không tự quyết thay. Cổng duyệt không bao giờ được coi là đã qua chỉ vì bạn chạy `resume`. Có thể đóng phiên rồi mở lại; mọi trạng thái nằm trong file. (`/devloopflow:run <id>` vẫn tiếp tục được task như trước.)

### 5. Khi kiểm AC báo FAIL

Kiểm AC chạy **một lần**. Có FAIL thì plugin dừng; **mọi AC phải PASS mới đóng được task**. Mọi FAIL được lưu trong `.devloopflow/verify/<id>/fails.md` (do `ac-verifier` soạn, agent chính ghi vào file). Bạn có hai cách:
1. **Tự sửa**, rồi chạy lại riêng việc kiểm AC:
   ```
   /devloopflow:verify-ac 20260315-dang-nhap-email lại
   ```
   Mặc định nó chỉ chạy lại các mục còn `mở` trong `fails.md`. Muốn bắt lỗi hồi quy thì yêu cầu chạy lại toàn bộ AC.
2. **Nhờ plugin sửa:**
   ```
   /devloopflow:fix-verify 20260315-dang-nhap-email
   ```
   Thêm `V1-1 V1-2` để chỉ chọn một số FAIL. Nó giao `tdd` sửa **một lần** (test tái hiện trước), rồi **tự chạy lại `verify-ac` đúng một lần** cho các FAIL vừa sửa. Mọi AC PASS thì chạy `/devloopflow:resume <id>` để đóng task; còn FAIL thì dừng và báo bạn. Muốn chỉ sửa rồi dừng thì thêm `không kiểm lại`. FAIL thuộc loại "Lệch tài liệu" hoặc "Spec" thì nó không tự sửa mà hỏi bạn.

Xong thì `/devloopflow:resume <id>` để đi tiếp sang bước 10.

Nếu bạn bỏ hẳn một AC khỏi plan (đổi ý), sửa plan, duyệt lại và ghi vào Changelog của plan. Lần `verify-ac` sau sẽ đổi FAIL của AC đó sang `huỷ do đổi plan/spec` nên không còn chặn đóng task.

### 6. Lỗi nhẹ để xử lý sau: `fix-backlog`

Lỗi mức Low và Very Low không chặn task và bạn không phải quyết gì: reviewer ghi thẳng chúng vào `.devloopflow/review/backlog.md` ngay ở bước 8, kèm "phạm vi ảnh hưởng khi sửa" (file phải đổi, nơi gọi, test có thể bị ảnh hưởng, mức Hẹp/Vừa/Rộng). Khi rảnh:
```
/devloopflow:fix-backlog          # chọn mục để sửa
/devloopflow:fix-backlog B-1 B-3  # hoặc nêu id
```
Nó giao `tdd` sửa một lần, ghi sổ lỗi, cập nhật trạng thái trong backlog. Bản sửa chưa qua review hay kiểm AC; nếu mục chạm hành vi quan trọng thì chạy lại `verify-ac`.

### 7. Dùng từng skill rời

Không cần chạy cả `run`. Mỗi skill dùng riêng được:

| Lệnh | Dùng khi |
|---|---|
| `/devloopflow:status [id]` | Chỉ xem task đang ở bước nào và cần làm gì tiếp |
| `/devloopflow:resume [id]` | Xem rồi làm tiếp luôn task đang dở |
| `/devloopflow:open-issues [backlog\|verify\|review\|id]` | Biết còn bao nhiêu lỗi tồn đọng và nằm ở sổ nào |
| `/devloopflow:doctor [nhanh]` | Kiểm môi trường và phiên bản; `nhanh` bỏ bước giao thử subagent |
| `/devloopflow:small-task <mô tả>` | Làm việc nhỏ với quy trình rút gọn (không dùng cho việc đụng API, dữ liệu, quyền, bảo mật) |
| `/devloopflow:sync-docs [id]` | Cập nhật tài liệu liên quan sau khi task xong (bạn duyệt từng chỗ) |
| `/devloopflow:remember <điều cần nhớ>` | Dặn nhanh plugin một điều (ví dụ `luôn hỏi tôi trước khi đổi schema DB`), ghi vào `MEMORY.md` |
| `/devloopflow:reflect [id] [ghi chú]` | Ghi kinh nghiệm của task, và điều bạn muốn plugin nhớ (ví dụ `lần sau luôn hỏi tôi trước khi đổi schema`), vào `MEMORY.md` |
| `/devloopflow:explore <mô tả>` | Muốn biết tài liệu và code nào liên quan đến một việc |
| `/devloopflow:write-spec <mô tả>` | Muốn chốt thiết kế (làm gì, vì sao) trước khi làm |
| `/devloopflow:write-plan <mô tả>` | Chỉ cần một plan chi tiết, chưa code |
| `/devloopflow:tdd-task <id sub-task hoặc mô tả + AC>` | Làm một việc cụ thể bằng TDD, hoặc sửa một lỗi (test tái hiện đỏ trước) |
| `/devloopflow:review-code <id hoặc phạm vi>` | Nhờ review độc lập một đoạn code |
| `/devloopflow:verify-ac <id hoặc danh sách AC>` | Nghiệm thu bằng chạy thật |
| `/devloopflow:fix-verify <id>` | Sửa các FAIL của kiểm AC |
| `/devloopflow:fix-backlog [B-1 ...]` | Xử lý lỗi nhẹ trong backlog |
| `/devloopflow:record-error <mô tả lỗi đã sửa>` | Ghi một lỗi đã sửa vào `.devloopflow/errors/` để lần sau không lặp |

Dùng rời thì không có plan hay task file, nên bạn truyền mô tả và AC trực tiếp trong lệnh; skill nào thiếu thông tin cần thiết sẽ hỏi lại thay vì đoán.

### 8. File được tạo trong dự án

Mọi thứ nằm trong `.devloopflow/`:
```
.devloopflow/
├── devloopflow.md        # cấu hình quy trình: lệnh, cách kiểm AC, cách viết test, chỗ rủi ro, bản đồ tài liệu nguồn (do init tạo, bạn có thể sửa)
├── specs/<id>.md         # spec đã duyệt
├── plans/                # draft → active → completed
├── approved/<id>.md      # bản plan đã duyệt, dùng để review và kiểm AC
├── tasks/                # active/ và completed/, mỗi task một file
├── errors/               # sổ lỗi đã sửa (INDEX.md + mỗi lỗi một file)
├── verify/<id>/          # report-<n>.md, fails.md (được commit); evidence/ (bị .gitignore chặn)
├── review/backlog.md     # lỗi nhẹ để xử lý sau; quá 30 mục thì tự tách thành thư mục backlog/ (INDEX.md + B-<n>.md + archive/)
├── MEMORY.md             # bản đồ kinh nghiệm cho agent đọc (một dòng một bài học, gom theo vùng)
└── memory/               # chi tiết: mỗi bài học một file M-<n>.md, LOG.md, archive/; planner, tdd, code-reviewer chỉ mở file khớp việc đang làm
```
Thư mục `evidence/` chứa log và ảnh chụp thô nên không bao giờ lên git. Các file còn lại nên commit để cả nhóm dùng chung.

### 9. Lưu ý quan trọng

- **Plugin không đụng git.** Không tự commit, tạo nhánh hay push; bạn tự làm.
- **Không bịa.** Quy tắc nghiệp vụ nào không có nguồn thì plugin ghi "CHƯA CÓ NGUỒN" và hỏi bạn, thay vì đoán.
- **Plugin nhớ và học dần.** Sau mỗi task, `reflect` ghi vào `.devloopflow/MEMORY.md` điều hay quên, điều đã học, ý của bạn (trích nguyên văn) và cách làm lần sau; `planner`, `tdd`, `code-reviewer` đọc lại ở các task sau. Mục nào cũng có bằng chứng; task thuận lợi thì không ghi gì cho đủ. Bạn muốn dặn thêm bất kỳ lúc nào thì dùng `/devloopflow:remember <điều cần nhớ>`. `MEMORY.md` là bản đồ (mỗi bài học một dòng trỏ tới `memory/M-<n>.md`, gom theo vùng); chi tiết nằm trong `.devloopflow/memory/`. Bạn sửa hoặc xoá mục sai trực tiếp trong file được.
- **Plugin chỉ sửa tài liệu dự án qua `sync-docs`, và chỉ chỗ bạn đã duyệt.** Riêng `.devloopflow/devloopflow.md` là file của plugin nên được tự cập nhật, kèm báo lại.
- **Plan là phần bạn phải đọc kỹ.** Không còn bước audit plan bằng subagent, nên bạn là người kiểm chính ở bước 4.
- **Docs dự án thắng skill.** Tài liệu dự án mâu thuẫn với quy tắc của plugin thì theo tài liệu dự án.
- **Codex cần có công cụ subagent** (`spawn_agent`; Codex hiện bật multi-agent theo mặc định, không cần `multi_agent = true`); nếu công cụ này không có, cập nhật Codex CLI rồi mở phiên mới, nếu không các vai trò review và kiểm AC mất tính độc lập. OpenCode dùng công cụ `subagent` (built-in `general`/`explore` hoặc các agent `dlf-*` đã cấu hình; xem `skills/conventions/references/opencode.md`).

## Cấu trúc

```
devloopflow/
├── .claude-plugin/   .codex-plugin/   .agents/plugins/    # manifest Claude Code và Codex
├── .antigravity-plugin/  mcp_config.json  rules/AGENTS.md  assets/logo.svg   # plugin Antigravity
└── skills/<skill>/SKILL.md [+ role.md] [+ references/] [+ templates/]   # dùng chung cho mọi nền tảng
```

## Quy tắc cốt lõi

Không bịa, không tóm tắt khi ghi file, mọi fact có nguồn; không viết code trước khi plan được duyệt; code do `tdd` viết (kể cả sửa lỗi: test tái hiện đỏ trước, rồi mới sửa), review và kiểm AC do subagent context sạch; finding Critical/High/Medium phải fix ngay qua test tái hiện, finding Low/Very Low ghi sổ hoãn để user quyết ở cuối; không đụng git; docs của dự án mâu thuẫn skill thì theo docs dự án.

## Ghi nguồn

Kỷ luật TDD (`skills/tdd-task/`) và quy tắc viết test (`references/writing-good-tests.md`) chuyển thể sang tiếng Việt từ skill `test-driven-development` của [obra/superpowers](https://github.com/obra/superpowers) (giấy phép MIT, Copyright (c) 2025 Jesse Vincent).

## Khi subagent báo không ghi được file

- Claude Code chặn subagent ghi file báo cáo (lỗi `Subagents should return findings as text, not write report files`). Từ v0.3.10, `verify-ac` đã xử lý: `ac-verifier` trả `report-<n>.md` và `fails.md` dạng văn bản, agent chính ghi vào file. Không cần cấp thêm quyền.
- Thấy lỗi ghi file khác thì chạy `/devloopflow:doctor` (giao thử subagent ghi file, in lỗi nguyên văn và cách khắc phục), và kiểm phiên bản plugin đã là bản mới nhất chưa.
- OpenCode: kiểm `permissions` của agent cho phép `edit` trong `.devloopflow/verify/` (với `dlf-ac-verifier`) hoặc `.devloopflow/verify/.doctor/` (bước thử của `doctor`), và `subagent` được phép gọi các agent `dlf-*`; xem `skills/conventions/references/opencode.md`.

## Phát hành (cho người bảo trì)

- `python scripts/check-docs.py`: kiểm version đồng nhất giữa các manifest và marketplace Claude Code, frontmatter của mọi `SKILL.md`, mọi đường dẫn tương đối trong tài liệu có file thật, mô tả plugin khớp danh sách skill, mô tả plugin khớp nhau giữa các manifest (`.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`), bảng Skill trong README khớp thư mục `skills/`, mọi tham chiếu `/devloopflow:<skill>` là skill có thật. Lỗi thì thoát mã 1.
- `scripts/release.sh <x.y.z> "<mô tả ngắn>" [--notes-file <file>] [--dry-run]`: chạy kiểm tài liệu, nâng version ở ba file, commit, push, tag, tạo GitHub Release. `--dry-run` chỉ kiểm và in ghi chú release.
