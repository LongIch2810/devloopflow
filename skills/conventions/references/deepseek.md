# DeepSeek: dùng như model provider

DeepSeek không có CLI hay công cụ subagent riêng. Dùng DeepSeek như **model provider** qua một trong ba nền tảng plugin hỗ trợ: Claude Code (endpoint Anthropic-compatible), Codex (Responses API) hoặc OpenCode (provider có sẵn). Quy tắc chung về giao subagent: `nen-tang.md`.

## Tên mức và effort
Theo đa số đánh giá hiện có, dòng `flash` (bản mới nhất, API `deepseek-flash`) mạnh hơn dòng `pro` cũ ở coding, agent/tool use và reasoning, lại rẻ và nhanh hơn. Plugin dùng **dòng `flash` cho cả ba mức** và phân biệt mức bằng **effort** (`low`, `high`, `max` — tuỳ nền tảng/provider hỗ trợ), không chép cứng model ID có số phiên bản vào skill/tài liệu:

| Mức | DeepSeek | Effort | Dùng cho |
|---|---|---|---|
| mạnh | `flash` | `max` | `planner`; `code-reviewer` khi diff lớn/rủi ro; vòng sửa 4-5 |
| vừa | `flash` | `high` | `tdd`, `spec-reviewer`, `code-reviewer`, `ac-verifier` (mức mặc định) |
| nhỏ | `flash` | `low` | `explorer` (việc cơ học) |

- `pro` là dòng cũ hơn (bản 0813), yếu hơn ở coding/agent/reasoning và đắt hơn; **không dùng mặc định**. Chỉ cân nhắc khi user yêu cầu rõ một việc nặng kiến thức/GPQA và chấp nhận đổi model.
- Bảng mức chung (Claude/OpenAI/DeepSeek): `nen-tang.md` mục "Chọn model". Model DeepSeek dòng `flash` cũng nhận ảnh; không cần đổi tên skill.
- Khi cấu hình, lấy đúng tên model `flash` mà provider/nền tảng đang cung cấp trong danh sách model của phiên (API DeepSeek đặt tên `deepseek-flash`; dùng đúng tên provider hiển thị). Effort chỉ đặt `low`/`high`/`max`; nếu provider không nhận `max` thì dùng `high` và báo user.

## Dùng DeepSeek qua Claude Code
- Trỏ Claude Code vào endpoint Anthropic-compatible của DeepSeek: đặt `ANTHROPIC_BASE_URL=https://api.deepseek.com/anthropic` và `ANTHROPIC_AUTH_TOKEN=<khóa API DeepSeek>` (lấy khóa ở DeepSeek Platform).
- Đặt TẤT CẢ biến model về dòng `flash` của DeepSeek: `ANTHROPIC_MODEL`, `ANTHROPIC_DEFAULT_HAIKU_MODEL`, `ANTHROPIC_DEFAULT_SONNET_MODEL`, `ANTHROPIC_DEFAULT_OPUS_MODEL`, `CLAUDE_CODE_SUBAGENT_MODEL` (giá trị là tên model `flash` hiện hành trong tài liệu tích hợp Claude Code của DeepSeek, xem liên kết dưới). Đặt rõ `ANTHROPIC_DEFAULT_OPUS_MODEL` về `flash` để không bị ánh xạ mặc định sang dòng `pro` cũ.
- Các skill vẫn gọi `model: "haiku" | "sonnet" | "opus"` như bình thường; Claude Code ánh xạ bí danh sang model DeepSeek đã đặt ở trên. Không cần sửa skill.
- Effort: dùng `CLAUDE_CODE_EFFORT_LEVEL` (DeepSeek khuyến nghị mức cao) hoặc tham số `effort` của Agent tool nếu phiên hỗ trợ; muốn phân biệt theo mức thì đặt `low` cho `explorer`, `high` cho vai trò vừa, `max` cho `planner`/vòng sửa 4-5. Tham khảo hướng dẫn tích hợp Claude Code của DeepSeek: https://api-docs.deepseek.com/quick_start/agent_integrations/claude_code

## Dùng DeepSeek qua Codex
- Khai báo DeepSeek làm model provider trong Codex theo hướng dẫn tích hợp Codex của DeepSeek (script cài một chạm hoặc sửa tay `~/.codex/config.toml` + `~/.codex/models.json` của Codex): https://api-docs.deepseek.com/quick_start/agent_integrations/codex
- Cấu hình chính: provider `deepseek` với base URL của DeepSeek, `wire_api = "responses"`, khóa API, và file catalog model cho Codex. Sau khi cấu hình, danh sách model của phiên Codex có model DeepSeek dòng `flash`.
- Trong phiên Codex dùng DeepSeek, chọn model `flash` cho cả ba mức (model ID thật trong danh sách model của phiên); **effort theo mức**: `explorer` → `low`; `spec-reviewer`, `tdd`, `code-reviewer`, `ac-verifier` → `high`; `planner`, `code-reviewer` diff lớn/rủi ro, vòng sửa 4-5 → `max`. Nếu phiên không nhận `max`, dùng `high` và báo user. `reasoning_effort` phải đặt tường minh mỗi lần `spawn_agent` như `codex.md`.
- `spawn_agent`/`followup_task` hoạt động theo Codex đang chạy (xem `codex.md`); không cần bật thêm cờ multi-agent.

## Dùng DeepSeek qua OpenCode
- Trong OpenCode chạy `/connect`, chọn provider `deepseek`, dán khóa API DeepSeek; hoặc khai báo provider/khóa trong `opencode.jsonc`. Chọn model DeepSeek dòng `flash` từ danh sách model của provider (tài liệu tích hợp OpenCode của DeepSeek: https://api-docs.deepseek.com/quick_start/agent_integrations/opencode).
- Gắn model + effort theo mức vào các subagent `dlf-*` trong `opencode.jsonc` (xem `opencode.md`): model dạng `<provider>/<model dòng flash>#<variant>`; với provider `deepseek`, model là `deepseek/deepseek-flash` và variant effort là `#low`, `#high`, `#max` (đã kiểm OpenCode nhận `low`/`high`/`max`; `medium` không có):
  - `dlf-explorer` → `#low`
  - `dlf-spec-reviewer`, `dlf-tdd`, `dlf-code-reviewer`, `dlf-ac-verifier` → `#high`
  - `dlf-planner`, `dlf-tdd-strong`, `dlf-code-reviewer-strong` → `#max`
- Skill, MCP Playwright và cách gọi subagent: xem `opencode.md`.

## Lưu ý
- `flash`, `pro` trong tài liệu là tên dòng model, không phải ID đầy đủ; luôn đối chiếu danh sách model của provider trong phiên trước khi cấu hình hoặc gọi subagent. Không chép tên model có số phiên bản vào skill/tài liệu của plugin.
- DeepSeek không tự bật/tắt công cụ subagent của nền tảng; nếu nền tảng đang chạy không gọi được subagent, áp dụng mục "Nền tảng không bật subagent" trong `nen-tang.md`.
- Không ghi khóa API vào file được commit (`.devloopflow/`, `opencode.jsonc` của dự án, tài liệu); dùng biến môi trường hoặc cấu hình toàn cục ngoài repo.
