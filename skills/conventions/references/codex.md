# Codex: giao subagent

Chuyển thể từ `codex-tools.md` của superpowers (obra/superpowers, MIT). Quy tắc chung và bảng vai trò: `nen-tang.md`. **Tin danh sách công cụ thật của phiên Codex hơn mọi bảng ở đây khi chúng mâu thuẫn**: tên công cụ phụ thuộc phiên bản multi-agent của model preset đang chạy.

## Bật subagent
Codex hiện bật multi-agent theo mặc định. Không cần thêm `multi_agent = true` vào `~/.codex/config.toml` (khoá cũ, bản mới không cần và có thể cảnh báo). Nếu phiên không có `spawn_agent`: cập nhật Codex CLI rồi mở phiên mới; vẫn không có thì dùng mục "Nền tảng không bật subagent" trong `nen-tang.md`.

## Giao việc
- Dùng `spawn_agent` với `fork_turns: "none"` cho mọi vai trò. Mặc định `"all"` sao chép hội thoại và **kế thừa model/effort của agent chính; tham số đổi `model` và `reasoning_effort` chỉ có hiệu lực với `fork_turns: "none"`**. Ví dụ `tdd`: `spawn_agent({task_name: "tdd", fork_turns: "none", model: "<model ID dòng terra trong phiên>", reasoning_effort: "high", message: "<role.md bỏ frontmatter + đầu vào>"})`.
- Prompt gồm: nội dung của file `role.md` tương ứng (đọc từ đường dẫn tuyệt đối; bỏ phần frontmatter ở đầu file) + đầu vào skill yêu cầu + mục "Đường dẫn tài liệu" với đường dẫn tuyệt đối.
- Nếu phiên có `agent_type` và thư mục `~/.codex/agents/`: file vai trò đặt ở đó có thể gắn vào agent con qua `agent_type`; chưa thấy công cụ này trong phiên thì dùng cách nạp `role.md` ở trên.
- Quyền chỉ-đọc không được ép bằng công cụ (giống Claude Code, xem `claude-code.md`): với `spec-reviewer` và `code-reviewer`, ghi rõ "chỉ đọc, không sửa file" trong prompt và agent chính kiểm `git status`/`git diff --stat` sau khi vai trò trả về (chỉ đọc, không đụng git). Với `ac-verifier`, ghi rõ chỉ được ghi trong `.devloopflow/verify/<id>/`.

## Chọn model và reasoning effort
- **Mỗi lần `spawn_agent` đặt rõ CẢ `model` LẪN `reasoning_effort`**, dùng model ID thật của phiên theo đúng dòng model (bảng dưới). Chỉ đặt `model` là bẫy: effort của agent con tự quay về mặc định của model đó, không theo effort của bạn.
- **Tên dòng model của Codex (tên mức, không phải model ID đầy đủ; số phiên bản đổi nhanh nên luôn lấy model ID thật từ danh sách model của phiên hiện tại):**

  | Tên mức | Dòng model | Ghi chú |
  |---|---|---|
  | mạnh | `sol` | mức mạnh trong plugin (mặc định cho `planner`, `spec-reviewer`, `code-reviewer`, `ac-verifier`) |
  | vừa | `terra` | mức vừa trong plugin (mặc định cho `tdd`) |
  | nhỏ | `luna` | mức nhỏ trong plugin (mặc định cho `explorer`) |
  | (không dùng trừ khi user chỉ định) | `astra` | mạnh nhất của Codex |

  Khi gọi `spawn_agent`, `model` là model ID thật trong danh sách model của phiên thuộc đúng dòng đó (ví dụ model slug trong `~/.codex/models.json` nếu phiên dùng provider khai báo ở đó; xem thêm `deepseek.md` nếu phiên dùng DeepSeek), không phải chép chuỗi `sol`/`terra`/`luna` một cách máy móc. Nếu phiên dùng provider khác: chọn model của provider đó theo mức trong `nen-tang.md` (DeepSeek: dùng dòng `flash` cho cả ba mức, effort `low`/`high`/`max` theo mức — xem `deepseek.md`).

  Reasoning effort của Codex: Light (`low` trong config), Medium, High, Extra High, Max, Ultra (tuỳ model).
- **Effort mặc định là `high` cho mọi vai trò.** Không để effort tự chọn hoặc tự nâng lên Extra High, Max, Ultra: các mức đó đốt token rất nhanh, nhất là khi nhiều subagent chạy nối nhau. Chỉ dùng mức cao hơn `high` khi user yêu cầu rõ. Hạ xuống `medium` với việc cơ học của `explorer`; riêng `tdd` do `fix-backlog` hoặc `fix-verify` giao dùng model mức mạnh (`sol`) với `medium`. Leo thang vòng sửa 4-5 đổi sang model mạnh hơn, vẫn giữ `high`.
- **Ánh xạ vai trò trên Codex (ưu tiên hơn mức mặc định chung trong `nen-tang.md`; chọn model ID thật của đúng dòng):** `planner`, `spec-reviewer`, `code-reviewer`, `ac-verifier` dùng dòng mạnh (`sol`) với effort `high`; `tdd` dùng dòng vừa (`terra`) với effort `high`; `explorer` dùng dòng nhỏ (`luna`) với effort `high` (việc cơ học có thể dùng `medium`). Vòng sửa 4-5 của `tdd` leo thang từ `terra` lên `sol`, vẫn giữ effort `high`.
- **Vẫn đối chiếu danh sách model được phép của phiên hiện tại trước khi `spawn_agent`:** có phiên chỉ nhận một số preset và báo lỗi cứng với phần còn lại. Nếu model ID dự định không có trong danh sách (hoặc có bản mới hơn), chọn model cùng dòng/mức trong danh sách đó và báo user đã thay gì. Không chép tên model từ phiên cũ mà không kiểm.
- Khuyên user đặt model mặc định cho subagent làm lưới chặn cuối trong `~/.codex/config.toml`: đặt `default_subagent_model` là model ID dòng mạnh (`sol`) đang dùng trong phiên, `default_subagent_reasoning_effort` là `high`; `explorer` và `tdd` vẫn phải chọn model riêng khi gọi:
  ```toml
  [agents]
  default_subagent_model = "<model ID dòng sol trong phiên>"
  default_subagent_reasoning_effort = "high"
  ```
- **Vòng sửa 4-5 (leo thang):** `spawn_agent` mới cho `tdd` với model mạnh hơn một bậc (`terra` lên `sol`) và effort tương ứng.

## Vòng sửa 1-3 và vòng đời
- Sửa tiếp bằng chính agent đang sửa: gửi finding còn mở bằng `followup_task`; công cụ này tự nạp lại agent bị hệ thống thu hồi. Không giao người sửa mới chỉ vì cho rằng agent đã giao không nhắn tiếp được.
- Phiên có `close_agent` (phiên bản multi-agent cũ): đóng reviewer ngay khi review trả về, đóng `tdd` sau khi review của sub-task đạt. Phiên bản mới không có `close_agent`: agent con xong sẽ tự bị thu hồi khi cần chỗ, để nguyên không tốn gì.

## Chờ subagent
- `wait_agent` là đăng ký sự kiện, không phải thăm dò: chờ lâu thức dậy ngay khi agent con có tin, độ trễ như chờ ngắn. Không chờ ngắn lặp đi lặp lại vì mỗi lần tốn một lượt gọi công cụ.
- Còn việc cục bộ để làm thì đừng chờ; kết quả của agent con xong sẽ tới ở lượt sau. Khi thật sự rảnh mà còn agent con đang chạy: `wait_agent` với `timeout_ms` 300000-600000, sau mỗi lần (thức dậy hay hết giờ) ghi một dòng trạng thái và chạy `list_agents`, truy lại agent nào xong mà chưa báo.
