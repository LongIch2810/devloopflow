---
name: write-plan
description: Làm rõ yêu cầu với user rồi giao subagent planner viết plan chi tiết (AC đo được, ma trận AC-test, sub-task cho TDD) vào .devloopflow/plans/draft/<id>.md, không bịa, mọi fact có nguồn. Dùng rời để chỉ lấy plan; cũng là bước 2-3 của /devloopflow:run. Write a detailed implementation plan.
argument-hint: "<mô tả task | id>"
---

# write-plan

Trên Codex, gọi `planner` bằng `spawn_agent` với `fork_turns: "none"`, model dòng mạnh (`sol`), `reasoning_effort: "high"`. Chọn model ID thật của đúng dòng đó trong danh sách model của phiên: `../conventions/references/codex.md`.

Trên Claude Code, gọi `planner` bằng Agent tool với `subagent_type: "general-purpose"` và `model: "opus"`, `effort: "high"` (luôn truyền `model`, không để kế thừa model phiên).

Trên OpenCode, gọi `planner` bằng công cụ `subagent` với `agent: "dlf-planner"` (chưa cấu hình: `general`), `prompt` = nội dung `role.md` + đầu vào; model chọn trong cấu hình agent theo mức mạnh (`../conventions/references/opencode.md`). Dùng DeepSeek: dùng dòng `flash` (bản mới nhất), effort theo mức (nhỏ `low`, vừa `high`, mạnh `max`) theo `../conventions/references/deepseek.md`.

Input: `$ARGUMENTS`.

Bước 0: đọc `../conventions/SKILL.md` và `.devloopflow/devloopflow.md` (nếu có). Chưa có kết quả khám phá thì chạy skill `explore` trước.

## Chất lượng plan
Tiêu chuẩn: một agent khác chưa thấy cuộc trò chuyện, chỉ đọc plan + docs dự án, phải làm đúng mà không cần hỏi lại. Plan là ngoại lệ của "bullet ngắn": rõ ràng, chi tiết, đầy đủ, nhưng vẫn bullet/bảng, không văn xuôi lan man. Chi tiết + ví dụ tốt/xấu + checklist: `references/writing-plan.md` (cạnh file này).
- Cụ thể tuyệt đối: path file, tên hàm/class/biến, kiểu dữ liệu, giá trị mẫu. Cấm: "xử lý phù hợp", "tối ưu", "v.v.", "tương tự", "tuỳ chọn", "nếu cần", TBD, TODO.
- Mọi quy tắc nghiệp vụ, field, endpoint, bảng đều dẫn nguồn; không có thì "CHƯA CÓ NGUỒN" và hỏi user.
- Mỗi sub-task độc lập kiểm thử được, đủ chi tiết cho 1 lượt TDD; quá lớn thì tách.
- AC đo bằng giá trị cụ thể (input mẫu → output/status/message). Mỗi AC ánh xạ ≥ 1 test có tên; mỗi test có input + expected. Có ma trận AC ↔ test.
- Mỗi sub-task có khối Interfaces (Consumes/Produces, chữ ký chính xác) khớp nhau giữa các sub-task. Có mục Review Focus: tối đa 5 input spec chưa nói tới mà dễ làm hỏng, mỗi dòng có test.
- Có "Thiết kế tổng thể", "Ngoài phạm vi", "Giả định" (user đã xác nhận hoặc có nguồn), `depends_on` theo thứ tự phụ thuộc.

## 2. Làm rõ (agent chính)
- Liệt kê điểm mơ hồ hoặc chưa có tài liệu kiểm chứng; hỏi user 1 lượt, đánh số, mỗi câu kèm đề xuất + lý do.
- Không hỏi điều docs đã trả lời. Lặp đến khi hết mơ hồ.
- Giữ câu hỏi và câu trả lời nguyên văn của user để truyền cho planner.

## 3. Viết plan (subagent planner)
- Agent chính gọi `planner` theo `references/planner.md` (hợp đồng gọi: đầu vào phải truyền, đầu ra phải trả, vòng hỏi-đáp). Vai trò và cách giao: `role.md`, `../conventions/references/nen-tang.md`.
- Đường dẫn tài liệu phải truyền (tuyệt đối): `references/writing-plan.md`, `templates/plan.md` (cạnh file này). Có spec đã duyệt: truyền thêm path `.devloopflow/specs/<id>.md`. Có `.devloopflow/devloopflow.md`: truyền thêm path (lệnh kiểm AC thật, cách viết test, chỗ rủi ro, quy tắc review riêng). Có `.devloopflow/MEMORY.md`: truyền thêm path và các mục `M-<n>` liên quan.
- Planner viết `.devloopflow/plans/draft/<id>.md` theo `templates/plan.md` + `references/writing-plan.md`, rồi tự chạy "Kiểm tra sẵn sàng".
- Planner trả về: path plan, kết quả checklist, "Câu hỏi cho user" (mọi chỗ "CHƯA CÓ NGUỒN"/mơ hồ), giả định cần xác nhận.
- Còn câu hỏi → agent chính hỏi user (quay lại bước 2), gọi planner lại kèm câu trả lời nguyên văn. Lặp đến khi planner không còn câu hỏi và checklist đạt hết.
- Agent chính ĐỌC TOÀN BỘ plan, mở kiểm các path nguồn được dẫn (có thật, nội dung khớp), kiểm checklist. Sai/thiếu/bịa → gửi lại planner kèm nhận xét cụ thể. Có spec đã duyệt: tự kiểm plan khớp spec (mỗi mục tiêu có ≥ 1 AC, không vượt "Phi mục tiêu", không trái "Ràng buộc"). Không trình duyệt plan chưa đạt.


## Kết thúc
- Dùng rời: báo user path plan + checklist, nhắc user tự đọc plan. Không tự sang bước code.
- Trong flow `run`: quay lại `run` (bước 4, cổng duyệt).
