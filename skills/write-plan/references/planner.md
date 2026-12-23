# Hợp đồng gọi planner

## Khi nào gọi
- Viết plan lần đầu (bước 3).
- Cập nhật theo góp ý của user ở cổng duyệt (bước 4).
- Cập nhật plan khi phải đổi giữa chừng, sau khi user đồng ý hướng sửa (bước 6).

## Đầu vào agent chính phải truyền (trong prompt, đầy đủ, không rút gọn)
- Mô tả task nguyên văn của user; `<id>`.
- Path spec đã duyệt (`.devloopflow/specs/<id>.md`) nếu có: plan phải khớp spec, mỗi mục tiêu của spec ánh xạ ≥ 1 AC, không vượt "Phi mục tiêu", không trái "Ràng buộc". Spec không đủ rõ để làm AC thì hỏi lại ở "Câu hỏi cho user", không tự sửa spec.
- Danh sách fact đã khám phá kèm path nguồn.
- Danh sách lỗi liên quan: path + quy tắc phòng tránh nguyên văn.
- Path `.devloopflow/devloopflow.md` (nếu có): lệnh kiểm AC thật, cách viết test, chỗ rủi ro, quy tắc review riêng; plan phải tôn trọng các quy tắc đó.
- Path `.devloopflow/MEMORY.md` (nếu có) và các mục `M-<n>` liên quan task (theo `[tag]`).
- Toàn bộ câu hỏi và câu trả lời nguyên văn của user.
- Lệnh test/lint/chạy app đã tìm được.
- Khi cập nhật: góp ý của user nguyên văn + path plan hiện tại.
- Chế độ của task (`mode` trong task file): với `nhỏ` (skill `small-task`), được ghi "Không áp dụng (task nhỏ): <lý do>" cho "Thiết kế tổng thể", "Thay đổi dữ liệu", "API contract tổng", "Rủi ro" khi thật sự không có (vẫn giữ tiêu đề mục), và chỉ một sub-task; các mục còn lại của template vẫn đầy đủ. Không truyền gì hoặc `đầy đủ` thì viết đủ mọi mục như thường lệ.

## Đầu ra planner phải trả
- Path plan (`.devloopflow/plans/draft/<id>.md`).
- Kết quả "Kiểm tra sẵn sàng": từng dòng đạt/không đạt + lý do.
- "Câu hỏi cho user": đánh số, mỗi câu kèm đề xuất + lý do (mọi chỗ CHƯA CÓ NGUỒN/mơ hồ).
- Giả định cần user xác nhận.

## Vòng lặp hỏi-đáp
1. Planner trả câu hỏi.
2. Agent chính hỏi user.
3. Agent chính gọi planner lại kèm câu trả lời nguyên văn.
4. Lặp đến khi không còn câu hỏi và checklist đạt hết.

## Agent chính phải kiểm sau khi nhận plan
- Đọc TOÀN BỘ plan.
- Mở kiểm các path nguồn được dẫn: có thật, nội dung khớp trích dẫn.
- Kiểm checklist; mục nào đạt giả (không đúng thực tế) thì gửi lại planner kèm nhận xét cụ thể.
- Đối chiếu Consumes/Produces giữa các sub-task (tên, tham số, kiểu trả về khớp từng ký tự); kiểm Review Focus có test trong ma trận.
- Không trình duyệt plan chưa đạt.

## Phạm vi ghi file của planner
- Chỉ ghi `.devloopflow/plans/draft/<id>.md`. Không sửa code, test, docs, config, `.devloopflow/approved/`, `.devloopflow/plans/active/`.
- Cập nhật theo góp ý: chỉ sửa đúng phần liên quan, giữ nguyên phần còn lại, thêm dòng vào "Changelog plan" (không xoá dòng cũ).
