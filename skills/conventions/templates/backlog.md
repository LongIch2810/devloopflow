# Backlog lỗi nhẹ (Low, Very Low) chờ xử lý
<!-- Do agent chính ghi vào .devloopflow/review/backlog.md NGAY khi code-reviewer báo finding Low/Very Low (bước 8 của run, hoặc review dùng rời), kèm "Phạm vi ảnh hưởng khi sửa" nguyên văn của reviewer. Được commit nên chỉ ghi tóm tắt và trích đoạn ngắn không nhạy cảm, không secret. Chỉ thêm, không xoá mục cũ; đổi trạng thái khi xử lý và ghi thêm dòng lịch sử. Xử lý các mục bằng /devloopflow:fix-backlog. -->

- Cập nhật lần cuối: <YYYY-MM-DD>
- Id `B-<n>` tăng dần trong toàn dự án, không dùng lại.

## Tổng hợp
| Id | Mức | Task nguồn | File:dòng | Tóm tắt (một dòng) | Phạm vi | Ngày ghi | Trạng thái |
|---|---|---|---|---|---|---|---|
| B-1 | Low | <task id> | <path>:<dòng> | <một dòng> | Hẹp | <YYYY-MM-DD> | chờ xử lý |

- Phạm vi: Hẹp | Vừa | Rộng (mức ảnh hưởng khi sửa, theo reviewer).
- Trạng thái: `chờ xử lý` | `đã sửa` | `bỏ` (finding sai, hoặc không còn áp dụng vì code đã đổi; ghi lý do trong lịch sử)

## Chi tiết

### B-<n> — <id finding gốc, ví dụ R2-3> [Low | Very Low]
- Task nguồn: <id> (`.devloopflow/tasks/completed/<id>.md`)
- File:dòng: <path>:<dòng>
- Finding (nguyên văn của reviewer): ...
- Căn cứ và đề xuất sửa (nguyên văn của reviewer): ...
- Test tái hiện đề xuất (nguyên văn của reviewer): <tên test> | input: <...> | kết quả mong đợi: <...>
- Phạm vi ảnh hưởng khi sửa (nguyên văn của reviewer): sẽ phải đổi: ... | nơi gọi/nơi dùng: ... | test có thể bị ảnh hưởng và test cần chạy lại: ... | lan sang module khác: có/không | mức: Hẹp | Vừa | Rộng
- Ngày ghi: <YYYY-MM-DD>
- Trạng thái: chờ xử lý | đã sửa | bỏ
- Lịch sử trạng thái (chỉ thêm): <ngày> — <trạng thái> — <task hoặc lần xử lý> — <file `.devloopflow/errors/` nếu đã sửa; lý do nếu bỏ>
