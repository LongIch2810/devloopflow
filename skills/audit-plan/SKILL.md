---
name: audit-plan
description: Audit plan nháp bằng subagent plan-auditor context sạch, đúng 1 vòng, theo checklist 12 mục; agent chính lưu report vào .devloopflow/plans/audits/. Dùng rời để kiểm tra một plan bất kỳ; cũng là bước 3b của /devloopflow:run. Audit an implementation plan with a clean-context subagent.
argument-hint: "<path plan | id>"
---

# audit-plan

Input: `$ARGUMENTS` (path `.devloopflow/plans/draft/<id>.md` hoặc `<id>`).

Bước 0: đọc `../conventions/SKILL.md` và `.devloopflow/devloopflow.md` (nếu có).

## Các bước
- Gọi `plan-auditor` (context sạch) MỘT lần. Chỉ truyền: path `.devloopflow/plans/draft/<id>.md`, mô tả task NGUYÊN VĂN của user, toàn bộ câu hỏi và câu trả lời nguyên văn của user, `.devloopflow/errors/INDEX.md`. KHÔNG truyền lập luận của agent chính hay planner.
- Plan-auditor không có Write: agent chính lưu report nguyên văn do plan-auditor trả về vào `.devloopflow/plans/audits/<id>.audit-<n>.md` (lần đầu `n=1`; plan đổi giữa chừng ở bước 6 rồi audit lại thì `n` tăng thêm 1) (theo `templates/plan-audit-report.md`).
   - Dùng rời mà không có "câu hỏi và câu trả lời nguyên văn của user" thì ghi rõ "Không có" trong prompt và để auditor đối chiếu với mô tả task + tài liệu dự án.
   - Đường dẫn tài liệu phải truyền (tuyệt đối): `references/plan-auditor.md`, `templates/plan-audit-report.md` (cạnh file này), `../write-plan/references/writing-plan.md`, `../write-plan/templates/plan.md`.
   - Vai trò và cách giao: `role.md`, `../conventions/references/nen-tang.md`.
- Kết luận PASS → sang bước 4.
- Có finding → agent chính gửi finding nguyên văn cho `planner` sửa (chỉ sửa đúng chỗ liên quan, thêm Changelog). KHÔNG audit lại bằng subagent: agent chính tự đối chiếu từng finding với plan đã sửa và ghi trạng thái từng finding (đã sửa đúng / chưa) vào "Lịch sử audit plan" của task.
- Còn finding chưa sửa đúng → dừng và báo user, không trình duyệt plan chưa đạt.
- Finding của plan-auditor KHÔNG ghi vào `.devloopflow/errors/` (lỗi trong plan chưa phải lỗi code đã xảy ra). Đọc `.devloopflow/errors/INDEX.md` trước khi sửa; cùng một finding lặp lại lần 2 sau khi planner sửa → dừng và báo user.
- Dẫn path report vào "Lịch sử audit plan" của task.

## Dùng rời
Sau khi lưu report: báo user kết luận + path report. Có finding thì hỏi user có muốn giao `planner` (skill `write-plan`) sửa không. Không tự sửa plan, không audit lại bằng subagent.
