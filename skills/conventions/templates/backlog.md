# Backlog lỗi nhẹ (Low, Very Low) chờ xử lý
<!-- Do agent chính ghi vào .devloopflow/review/backlog.md NGAY khi code-reviewer báo finding Low/Very Low (bước 8 của run, hoặc review dùng rời), kèm "Phạm vi ảnh hưởng khi sửa" nguyên văn của reviewer. Được commit nên chỉ ghi tóm tắt và trích đoạn ngắn không nhạy cảm, không secret. Chỉ thêm, không xoá mục cũ; đổi trạng thái khi xử lý và ghi thêm dòng lịch sử. Xử lý các mục bằng /devloopflow:fix-backlog. -->

- Cập nhật lần cuối: <YYYY-MM-DD>
- Id `B-<n>` tăng dần trong toàn dự án, không dùng lại.

## Tổng hợp
| Id | Mức | Task nguồn | File:dòng | Tóm tắt (một dòng) | Phạm vi | Ngày ghi | Trạng thái |
|---|---|---|---|---|---|---|---|
| B-1 | Low | <task id> | <path>:<dòng> | <một dòng> | Hẹp | <YYYY-MM-DD> | chờ xử lý |

- Phạm vi: Hẹp | Vừa | Rộng (mức ảnh hưởng khi sửa, theo reviewer).
- Trạng thái (ô PHẢI đúng MỘT trong bốn giá trị, không ghi thêm chữ vào ô; chi tiết như phần còn lại ghi ở "Lịch sử trạng thái" của mục): `chờ xử lý` | `sửa một phần` (đã sửa một phần, phần còn lại ghi ở lịch sử; vẫn tính là tồn đọng) | `đã sửa` | `bỏ` (finding sai, hoặc không còn áp dụng vì code đã đổi; ghi lý do trong lịch sử)
- Tồn đọng = trạng thái `chờ xử lý` hoặc `sửa một phần`. Cách đếm (BẮT BUỘC, mọi skill đếm backlog): chỉ đếm theo ô của cột có tiêu đề `Trạng thái` trong từng DÒNG DỮ LIỆU của bảng "Tổng hợp" (dòng bắt đầu bằng `| B-<n> |`, bỏ dòng tiêu đề và dòng `|---|`): xác định vị trí cột `Trạng thái` từ dòng tiêu đề, lấy đúng ô đó, cắt khoảng trắng, so khớp NGUYÊN ô với giá trị trạng thái — KHÔNG giả định trạng thái là ô cuối (bảng `backlog/INDEX.md` có thêm cột `Chi tiết` sau cột `Trạng thái`). TUYỆT ĐỐI không đếm số dòng hay số lần xuất hiện của cụm "chờ xử lý" trong file: cụm đó còn nằm ở tiêu đề, chú thích, khối "Chi tiết" và "Lịch sử trạng thái" nên sẽ đếm dư. Tự kiểm: số dòng bảng = chờ xử lý + sửa một phần + đã sửa + bỏ; không khớp thì có ô trạng thái sai giá trị, liệt kê id của dòng đó thay vì đoán, và số báo cho user phải bằng đúng số mục liệt kê.

## Chi tiết

### B-<n> — <id finding gốc, ví dụ R2-3> [Low | Very Low]
- Task nguồn: <id> (`.devloopflow/tasks/completed/<id>.md`)
- File:dòng: <path>:<dòng>
- Finding (nguyên văn của reviewer): ...
- Căn cứ và đề xuất sửa (nguyên văn của reviewer): ...
- Test tái hiện đề xuất (nguyên văn của reviewer): <tên test> | input: <...> | kết quả mong đợi: <...>
- Phạm vi ảnh hưởng khi sửa (nguyên văn của reviewer): sẽ phải đổi: ... | nơi gọi/nơi dùng: ... | test có thể bị ảnh hưởng và test cần chạy lại: ... | lan sang module khác: có/không | mức: Hẹp | Vừa | Rộng
- Ngày ghi: <YYYY-MM-DD>
- Trạng thái: chờ xử lý | sửa một phần | đã sửa | bỏ
- Lịch sử trạng thái (chỉ thêm): <ngày> — <trạng thái> — <task hoặc lần xử lý> — <file `.devloopflow/errors/` nếu đã sửa; lý do nếu bỏ>
