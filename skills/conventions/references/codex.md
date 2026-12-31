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
  | coding mặc định | `sol` | viết plan, triển khai, review code, kiểm tự động và xử lý lỗi |
  | trực quan và code có phạm vi rõ | `terra` | ảnh, screenshot, kiểm giao diện và bản sửa hẹp có test hồi quy rõ |
  | tác vụ tập trung | `luna` | tìm file và ký hiệu, đối chiếu cơ học, probe ngắn |
  | đặc biệt | `astra` | chỉ dùng cho bước phức tạp đã được người dùng duyệt cho chính task đó |

  Khi gọi `spawn_agent`, `model` là model ID thật trong danh sách model của phiên thuộc đúng dòng đó (ví dụ model slug trong `~/.codex/models.json` nếu phiên dùng provider khai báo ở đó; xem thêm `deepseek.md` nếu phiên dùng DeepSeek), không phải chép chuỗi `sol`/`terra`/`luna` một cách máy móc. Nếu phiên dùng provider khác: chọn model của provider đó theo mức trong `nen-tang.md` (DeepSeek: dùng dòng `flash` cho cả ba mức, effort `low`/`high`/`max` theo mức — xem `deepseek.md`).

  Reasoning effort của Codex: Light (`low` trong config), Medium, High, Extra High, Max, Ultra (tuỳ model).
### Bảng định tuyến cho mọi skill Codex

| Bước | Mặc định | Khi cần tăng |
|---|---|---|
| `explorer`, dò vị trí trong `init` và probe của `doctor` | Luna / `low` để tìm, liệt kê hoặc đối chiếu cơ học | Luna / `medium` nếu phải đối chiếu nhiều nguồn rõ phạm vi. Sol / `medium` nếu cần giải thích hành vi xuyên module hoặc xử lý nguồn mâu thuẫn. |
| `tdd`, gồm sửa finding, backlog và FAIL nghiệm thu | Sol / `medium` cho coding thường lệ. Có thể chọn Terra / `medium` khi bản sửa nằm trong một module, yêu cầu rõ và đã có test hồi quy cùng test cũ để kiểm. | Chuyển từ Terra sang Sol / `medium` nếu test chưa xanh hoặc phạm vi mở rộng. Dùng Sol / `high` khi test vẫn đỏ sau giả thuyết có kiểm chứng, hoặc thay đổi có rủi ro cao với trạng thái, dữ liệu hay tương thích. Vòng 4–5 dùng phiên sạch và mức Sol được chọn theo bằng chứng. |
| `spec-reviewer`, `code-reviewer` | Sol / `medium` | Sol / `high` cho thay đổi API công khai, dữ liệu, quyền, đồng thời hoặc contract giữa nhiều dịch vụ. |
| `ac-verifier` | Terra / `medium` cho screenshot, DOM và thao tác giao diện theo checklist. Sol / `medium` cho AC bằng test, API, log và kiểm ngữ nghĩa code. | Sol / `high` khi phải đối chiếu bằng chứng mâu thuẫn, AC xuyên dịch vụ hoặc rủi ro cao. Giữ quyết định nghiệm thu dựa trên test và bằng chứng độc lập. |
| `planner` | Sol / `medium` | Sol / `high` cho migration không dễ hoàn tác, nhiều ràng buộc tương tác hoặc thiết kế API qua nhiều hệ thống. |
| Bước đặc biệt đã duyệt | Astra / `low` | Astra / `medium` khi người dùng duyệt rõ cho bước đó và model hỗ trợ. |

Đây là điểm bắt đầu theo vai trò. Giữ mức hiện tại khi bằng chứng đã đủ và chỉ tăng effort khi có yêu cầu hoặc ca kiểm cụ thể cần suy luận sâu hơn. Các mức cao hơn `high` cần chỉ định rõ. Đối chiếu model ID và effort với danh sách của phiên trước khi gọi. Xem nguồn OpenAI và phạm vi thực nghiệm ở `kiem-chung-model-codex.md` (cạnh file này).

- **Kiểm trước mỗi lần gọi `spawn_agent`:** đặt rõ `fork_turns: "none"`, `model` và `reasoning_effort` theo bảng. Nếu một lệnh bị từ chối, giữ cả ba trường khi thử model cùng dòng khả dụng. Nếu thiếu cả dòng, dùng dòng nhẹ hơn khi vẫn đáp ứng được vai trò và báo model đã đổi. Khi công cụ không cho chọn model hoặc không còn lựa chọn phù hợp, dùng mục “Nền tảng không bật subagent” trong `nen-tang.md`; chạy vai trò thường lệ trong phiên mới với model được chọn rõ. Astra chỉ có đường vào qua ngoại lệ ở dưới.
- **Kiểm sau khi tạo subagent:** nếu công cụ trả model hoặc effort thực tế, đối chiếu với giá trị đã chọn trước khi giao tiếp việc. Nếu bị ép sang Astra ngoài ngoại lệ, dừng giao thêm, báo model thực tế và dùng đường dự phòng. Khi cần chẩn đoán, xem tham số lời gọi và model thực tế trong log của Codex. Model trên thanh chat là model của agent chính.
- **Ngoại lệ dùng Astra:** chỉ áp dụng khi người dùng chỉ định Astra cho một bước phức tạp cụ thể, hoặc duyệt một plan ghi rõ bước và lý do. Ví dụ lỗi liên dịch vụ chưa khoanh vùng được sau khi Sol đã kiểm tra hoặc migration có nguy cơ mất dữ liệu. Các bước khác áp dụng đúng bảng, kể cả khi phiên chính được mở bằng Astra.

## Vòng sửa 1-3 và vòng đời
- Sửa tiếp bằng chính agent đang sửa: gửi finding còn mở bằng `followup_task`; công cụ này tự nạp lại agent bị hệ thống thu hồi. Không giao người sửa mới chỉ vì cho rằng agent đã giao không nhắn tiếp được.
- Phiên có `close_agent` (phiên bản multi-agent cũ): đóng reviewer ngay khi review trả về, đóng `tdd` sau khi review của sub-task đạt. Phiên bản mới không có `close_agent`: agent con xong sẽ tự bị thu hồi khi cần chỗ, để nguyên không tốn gì.

## Chờ subagent
- `wait_agent` là đăng ký sự kiện, không phải thăm dò: chờ lâu thức dậy ngay khi agent con có tin, độ trễ như chờ ngắn. Không chờ ngắn lặp đi lặp lại vì mỗi lần tốn một lượt gọi công cụ.
- Còn việc cục bộ để làm thì đừng chờ; kết quả của agent con xong sẽ tới ở lượt sau. Khi thật sự rảnh mà còn agent con đang chạy: `wait_agent` với `timeout_ms` 300000-600000, sau mỗi lần (thức dậy hay hết giờ) ghi một dòng trạng thái và chạy `list_agents`, truy lại agent nào xong mà chưa báo.
