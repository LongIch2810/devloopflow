---
name: write-spec
description: Viết spec (tài liệu thiết kế: làm cái gì, vì sao) từ kết quả khám phá và hội thoại với user, lưu vào .devloopflow/specs/<id>.md, rồi chờ user duyệt trước khi viết plan. Chuyển thể từ bước brainstorming của superpowers. Dùng rời để chốt thiết kế; cũng là bước 2b của /devloopflow:run. Write and get approval for a design spec before planning.
argument-hint: "<mô tả task> | <id>"
---

# write-spec

Trên Codex, gọi `spec-reviewer` bằng `spawn_agent` với `fork_turns: "none"`, model dòng mạnh (`sol`), `reasoning_effort: "high"`. Chọn model ID thật của đúng dòng đó trong danh sách model của phiên: `../conventions/references/codex.md`.

Trên Claude Code, gọi `spec-reviewer` bằng Agent tool với `subagent_type: "general-purpose"` và `model: "sonnet"` (luôn truyền `model`, không để kế thừa model phiên).

Trên OpenCode, gọi `spec-reviewer` bằng công cụ `subagent` với `agent: "dlf-spec-reviewer"` (chưa cấu hình: `general`), `prompt` = nội dung `role.md` + đầu vào; model chọn trong cấu hình agent theo mức (`../conventions/references/opencode.md`). Dùng DeepSeek: dùng dòng `flash` (bản mới nhất), effort theo mức (nhỏ `low`, vừa `high`, mạnh `max`) theo `../conventions/references/deepseek.md`.

Đọc `../conventions/SKILL.md` trước (quy tắc ghi chép, thư mục). Spec trả lời "làm cái gì và vì sao"; plan (skill `write-plan`) trả lời "làm từng bước thế nào". Spec do agent chính viết (cần hỏi user qua lại), không giao subagent viết; chỉ giao subagent `spec-reviewer` đọc thử.

Số bước nhắc trong file này là số bước của flow `../run/SKILL.md`. Dùng rời thì thực hiện đúng các việc đó.

## Khi nào cần
- Tính năng hoặc thay đổi lớn, nhiều thành phần, hoặc yêu cầu còn mơ hồ: viết spec.
- Việc nhỏ, rõ (đổi một giá trị, sửa một lỗi có test tái hiện): user nói bỏ qua spec thì sang thẳng plan; ghi "Bỏ qua spec: <lý do user nêu>" vào task.

## Cách làm
1. Đầu vào: mô tả task nguyên văn, fact đã khám phá kèm path nguồn (bước 1), câu hỏi và trả lời ở bước 2. Đọc `.devloopflow/MEMORY.md` (nếu có): mục "Ý của user" và "Đã học được" liên quan task, để spec đúng ý user đã ghi; dẫn id `M-<n>` khi áp dụng.
2. Hỏi user theo kiểu superpowers: câu mở trước ("tình huống nào khiến bạn cần cái này?"), mỗi lượt một vấn đề, nói rõ chỗ nào là đoán của mình. Không hỏi điều tài liệu dự án đã trả lời.
3. Viết `.devloopflow/specs/<id>.md` (tạo thư mục `.devloopflow/specs/` nếu chưa có, ví dụ dự án đã chạy `init` từ trước; thêm `.gitkeep` nếu thư mục rỗng) theo `templates/spec.md`. Chỗ nào user chưa quyết thì ghi vào "Câu hỏi mở", không tự quyết thay user. Việc nhỏ cơ học tự chọn được thì ghi vào "Quyết định của agent" để user xem.
4. Tự kiểm bằng checklist cuối `templates/spec.md` (như "người xây" chưa thấy cuộc trò chuyện: chỉ đọc spec + docs dự án có hiểu cần làm gì không).
5. Kiểm bằng "người xây" context sạch (chuyển thể từ builder check của superpowers): giao subagent `spec-reviewer` (model vừa, chỉ đọc; hợp đồng: `role.md` cạnh file này) MỘT lần. Chỉ truyền: path spec, path các tài liệu nguồn spec dẫn, `.devloopflow/errors/INDEX.md`, path `.devloopflow/devloopflow.md` (nếu có), path `.devloopflow/MEMORY.md` (nếu có), đường dẫn tuyệt đối của `templates/spec.md`. KHÔNG truyền mô tả task hay lập luận của agent chính. Cách giao theo `../conventions/references/nen-tang.md`. Phân loại câu hỏi nó trả:
   - **Đã trả lời sẵn:** bổ sung câu trả lời vào spec.
   - **Nhỏ:** tự chọn, ghi vào "Quyết định của agent" của spec.
   - **Của user:** gom lại, hỏi user MỘT lượt (đánh số, kèm đề xuất + lý do), rồi cập nhật spec theo trả lời. Đây là lượt hỏi duy nhất của bước kiểm; không gọi lại `spec-reviewer`.
   Không có subagent: tự đọc spec như người xây chưa thấy cuộc trò chuyện và ghi giới hạn này cho user.
6. Trình user: path spec + tóm tắt ngắn + danh sách "Quyết định của agent", rồi DỪNG chờ.

## Cổng duyệt spec
- Chỉ qua cổng khi user nói rõ duyệt spec. Im lặng hay khen không phải là duyệt.
- User góp ý: sửa đúng chỗ đó, thêm dòng vào "Changelog spec" (không xoá dòng cũ), trình lại.
- Sau khi duyệt: ghi `status: approved` và ngày duyệt. Chưa duyệt spec thì KHÔNG gọi `planner`.
- Spec đã duyệt không sửa im lặng: đổi phải qua user duyệt lại, ghi changelog. Plan sau đó phải khớp spec; spec đổi thì plan phải cập nhật và user duyệt lại.

## Bất biến
- Không đoán, không bịa; mọi fact dẫn nguồn, chỗ chưa có nguồn ghi "CHƯA CÓ NGUỒN" và hỏi user.
- Spec không chứa chi tiết cài đặt (tên hàm, từng bước code): phần đó thuộc plan.
- Không đụng git.
