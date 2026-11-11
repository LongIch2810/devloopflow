# Codex: giao subagent

Chuyển thể từ `codex-tools.md` của superpowers (obra/superpowers, MIT). Quy tắc chung và bảng vai trò: `nen-tang.md`. **Tin danh sách công cụ thật của phiên Codex hơn mọi bảng ở đây khi chúng mâu thuẫn**: tên công cụ phụ thuộc phiên bản multi-agent của model preset đang chạy.

## Bật subagent
Codex hiện bật multi-agent theo mặc định. Nếu phiên không có `spawn_agent`, kiểm tra cấu hình và bật trong `~/.codex/config.toml`:
```toml
[features]
multi_agent = true
```
Chưa bật thì dùng mục "Nền tảng không bật subagent" trong `nen-tang.md`.

## Giao việc
- Dùng `spawn_agent` với `fork_turns: "none"` cho mọi vai trò. Mặc định `"all"` sao chép hội thoại và **kế thừa model/effort của agent chính; tham số đổi `model` và `reasoning_effort` chỉ có hiệu lực với `fork_turns: "none"`**. Ví dụ `tdd`: `spawn_agent({task_name: "tdd", fork_turns: "none", model: "gpt-6.1-terra", reasoning_effort: "high", message: "<role.md bỏ frontmatter + đầu vào>"})`.
- Prompt gồm: nội dung của file `role.md` tương ứng (đọc từ đường dẫn tuyệt đối; bỏ phần frontmatter ở đầu file) + đầu vào skill yêu cầu + mục "Đường dẫn tài liệu" với đường dẫn tuyệt đối.
- Từ Codex 0.145 trở lên, file vai trò đặt trong `~/.codex/agents/` có thể gắn vào agent con qua `agent_type`; chưa thấy công cụ này trong phiên thì dùng cách nạp `role.md` ở trên.
- Quyền chỉ-đọc không được ép bằng công cụ (giống Claude Code, xem `claude-code.md`): với `spec-reviewer` và `code-reviewer`, ghi rõ "chỉ đọc, không sửa file" trong prompt và agent chính kiểm `git status`/`git diff --stat` sau khi vai trò trả về (chỉ đọc, không đụng git). Với `ac-verifier`, ghi rõ chỉ được ghi trong `.devloopflow/verify/<id>/`.

## Chọn model và reasoning effort
- **Mỗi lần `spawn_agent` đặt rõ CẢ `model` LẪN `reasoning_effort`**, dùng Model ID đầy đủ theo ánh xạ vai trò bên dưới. Chỉ đặt `model` là bẫy: effort của agent con tự quay về mặc định của model đó, không theo effort của bạn.
- **Model Codex mới nhất (theo trang models của Codex, kiểm lúc viết; số phiên bản đổi nhanh, luôn đối chiếu lại):**

  | Tên | Model ID | Ghi chú |
  |---|---|---|
  | Sol 6.1 | `gpt-6.1-sol` | mức mạnh trong plugin |
  | Terra 6.1 | `gpt-6.1-terra` | mức vừa trong plugin; cần Codex CLI 0.159.0 trở lên |
  | Luna 6 | `gpt-6-luna` | mức nhỏ trong plugin; không hỗ trợ effort Ultra |
  | Astra 6 | `gpt-6-astra` | mạnh nhất của Codex; plugin không dùng trừ khi user chỉ định |

  Reasoning effort của Codex: Light (`low` trong config), Medium, High, Extra High, Max, Ultra (tuỳ model).
- **Effort mặc định là `high` cho mọi vai trò.** Không để effort tự chọn hoặc tự nâng lên Extra High, Max, Ultra: các mức đó đốt token rất nhanh, nhất là khi nhiều subagent chạy nối nhau. Chỉ dùng mức cao hơn `high` khi user yêu cầu rõ. Hạ xuống `medium` với việc cơ học của `explorer`; riêng `tdd` do `fix-backlog` hoặc `fix-verify` giao dùng `gpt-6.1-sol` với `medium`. Leo thang vòng sửa 4-5 đổi sang model mạnh hơn, vẫn giữ `high`.
- **Ánh xạ vai trò trên Codex (ưu tiên hơn mức mặc định chung trong `nen-tang.md`; dùng Model ID đầy đủ):** `planner`, `spec-reviewer`, `code-reviewer`, `ac-verifier` dùng `gpt-6.1-sol` với effort `high`; `tdd` dùng `gpt-6.1-terra` với effort `high`; `explorer` dùng `gpt-6-luna` với effort `high` (việc cơ học có thể dùng `medium`). Vòng sửa 4-5 của `tdd` leo thang từ `gpt-6.1-terra` lên `gpt-6.1-sol`, vẫn giữ effort `high`.
- **Vẫn đối chiếu danh sách model được phép của phiên hiện tại trước khi `spawn_agent`:** có phiên chỉ nhận một số preset và báo lỗi cứng với phần còn lại. Nếu Model ID dự định không có trong danh sách (hoặc có bản mới hơn), chọn model cùng mức trong danh sách đó và báo user đã thay gì. Không chép tên model từ phiên cũ mà không kiểm.
- Khuyên user đặt model mặc định cho subagent làm lưới chặn cuối trong `~/.codex/config.toml`. Mặc định Sol giữ chất lượng cho các vai trò review; `explorer` và `tdd` vẫn phải chọn model riêng khi gọi:
  ```toml
  [agents]
  default_subagent_model = "gpt-6.1-sol"
  default_subagent_reasoning_effort = "high"
  ```
- **Vòng sửa 4-5 (leo thang):** `spawn_agent` mới cho `tdd` với model mạnh hơn một bậc (`gpt-6.1-terra` lên `gpt-6.1-sol`) và effort tương ứng.

## Vòng sửa 1-3 và vòng đời
- Sửa tiếp bằng chính agent đang sửa: gửi finding còn mở bằng `followup_task`; công cụ này tự nạp lại agent bị hệ thống thu hồi. Không giao người sửa mới chỉ vì cho rằng agent đã giao không nhắn tiếp được.
- Phiên có `close_agent` (phiên bản multi-agent cũ): đóng reviewer ngay khi review trả về, đóng `tdd` sau khi review của sub-task đạt. Phiên bản mới không có `close_agent`: agent con xong sẽ tự bị thu hồi khi cần chỗ, để nguyên không tốn gì.

## Chờ subagent
- `wait_agent` là đăng ký sự kiện, không phải thăm dò: chờ lâu thức dậy ngay khi agent con có tin, độ trễ như chờ ngắn. Không chờ ngắn lặp đi lặp lại vì mỗi lần tốn một lượt gọi công cụ.
- Còn việc cục bộ để làm thì đừng chờ; kết quả của agent con xong sẽ tới ở lượt sau. Khi thật sự rảnh mà còn agent con đang chạy: `wait_agent` với `timeout_ms` 300000-600000, sau mỗi lần (thức dậy hay hết giờ) ghi một dòng trạng thái và chạy `list_agents`, truy lại agent nào xong mà chưa báo.
