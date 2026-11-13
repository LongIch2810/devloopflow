---
id: YYYYMMDD-<slug>
title: <tiêu đề>
status: draft   # draft | approved | blocked | completed
created_at: YYYY-MM-DD
approved_at:
---

> Ghi đầy đủ, không tóm tắt, không cắt bớt, không bịa. Thiếu nguồn thì ghi CHƯA CÓ NGUỒN và hỏi user.

# <title>

## Mục tiêu và bối cảnh
- Vì sao làm:
- Ai dùng:

## Khám phá
- <fact nguyên văn> — nguồn: `<path>:<dòng>`

## Lỗi cũ cần tránh
- `.devloopflow/errors/<file>.md` — quy tắc phòng tránh (nguyên văn): "..."
- (hoặc) Đã kiểm .devloopflow/errors/INDEX.md, không có lỗi liên quan

## Quyết định
- Câu hỏi: <nguyên văn> → Trả lời của user: "<nguyên văn>"

## Giả định
- <giả định> — xác nhận bởi: <user ở câu số / nguồn path>

## Phạm vi
- Trong:
- Ngoài:

## Thiết kế tổng thể
- Luồng chính:
  1. ...
- Thành phần tham gia:
- Quyết định thiết kế | lý do | phương án đã loại:

## Thay đổi dữ liệu
- Bảng/cột/index/migration/rollback: ... (hoặc "Không có" + lý do)

## API contract tổng
- Method, path, quyền, request, response, bảng mã lỗi: ... (hoặc "Không có" + lý do)

## AC tổng end-to-end
(mỗi AC một dòng riêng, có checkbox; chỉ tick `[x]` khi AC đã được kiểm PASS)
- [ ] E2E-AC-1: Given <input mẫu> When ... Then <output/status/message mong đợi> (kiểm: ...)
- [ ] E2E-AC-2: ...

## Review Focus
- (tối đa 5 dòng, xếp theo khả năng gặp nhất; mỗi dòng: input/điều kiện mà spec và AC chưa nói tới → hành vi một người dùng bình thường sẽ mong đợi → test ở sub-task nào. Không có thì ghi "Đã kiểm, không có" kèm lý do)
- RF-1: <input/điều kiện> → <hành vi mong đợi> — test: `test_...` (ST-?)

## Sub-tasks

### ST-1: <tên>
- depends_on: -
- Interfaces (sub-task chỉ thấy phần của mình nên ghi đủ để không phải đoán tên/kiểu):
  - Consumes (dùng của sub-task trước): `<tên>(<tham số: kiểu>): <kiểu trả về>` từ ST-? (hoặc "Không có")
  - Produces (sub-task sau sẽ dùng): `<tên>(<tham số: kiểu>): <kiểu trả về>` (hoặc "Không có")
- Mục tiêu:
- AC riêng (mỗi AC một dòng riêng, có checkbox; tick `[x]` khi AC PASS):
  - [ ] ST-1.AC-1: Given <giá trị cụ thể> When ... Then <giá trị cụ thể> (kiểm: unit/integration/curl/screenshot)
  - [ ] ST-1.AC-2: ...
- Plan chi tiết:
  - File tạo/sửa (path + thay đổi cụ thể):
  - Chữ ký hàm/class:
  - DTO/schema (field | kiểu | bắt buộc? | ràng buộc | mặc định):
  - DB/migration (bảng, cột, index, rollback):
  - API (method, path, quyền, request, response thành công, bảng mã lỗi + message):
  - Các bước xử lý:
    1. ...
  - Quy tắc nghiệp vụ (kèm nguồn):
  - Bảng edge case (tình huống → hành vi mong đợi):
  - Ảnh hưởng tới code hiện có (ai gọi, sửa gì theo):
  - Tác dụng phụ (log, event, cache, mail...):
- Lỗi cũ liên quan: `.devloopflow/errors/<file>.md` → quy tắc phải tuân thủ (hoặc "Không có")
- Test viết trước:
  - [ ] `test_ST1_AC1_...` — input: ... — expected: ...
- Tiến độ:
  - [ ] Red  - [ ] Green  - [ ] Refactor  - [ ] Test module xanh

## Ma trận AC ↔ test
| AC | Test | Input | Expected |
|----|------|-------|----------|

## Rủi ro
- <rủi ro> — cách giảm:

## Lệnh kiểm tra
- Lint: `...`
- Typecheck: `...`
- Test: `...`
- Build: `...` (dự án không có lệnh build thì ghi "Không có lệnh build" kèm lý do)
- Coverage: `...`
- Chạy app: `...` — URL/port: ...

## Câu hỏi mở
- (phải rỗng khi trình duyệt)

## Changelog plan
- YYYY-MM-DD: tạo plan nháp (chỉ thêm, không xoá)

## Kiểm tra sẵn sàng
- [ ] Không còn từ mơ hồ, TBD, TODO, "v.v.", "CHƯA CÓ NGUỒN"
- [ ] Mọi fact/quy tắc/field/endpoint có path nguồn hoặc nằm trong "Quyết định" của user; không có thông tin tự suy đoán
- [ ] Không có mục nào bị bỏ, rút gọn hoặc tóm tắt so với template
- [ ] Interfaces: mọi Consumes của một sub-task khớp đúng tên, tham số, kiểu trả về với Produces của sub-task nó phụ thuộc
- [ ] Review Focus: mỗi dòng có test trong ma trận AC ↔ test (hoặc ghi "Đã kiểm, không có")
- [ ] Mục "Câu hỏi mở" rỗng, mục "Giả định" đã được xác nhận
- [ ] Mỗi sub-task có: AC riêng đo được, plan chi tiết riêng, danh sách test có input/expected
- [ ] Mọi AC có ít nhất 1 test trong ma trận AC ↔ test; mọi test thuộc 1 AC
- [ ] Đủ AC cho happy path, input sai/thiếu, quyền, biên, lỗi hệ thống
- [ ] Mọi AC (E2E-AC-n và ST-n.AC-k) nằm trên một dòng riêng, bắt đầu bằng `- [ ]` (chưa làm thì để trống, không tick trước)
- [ ] File tạo/sửa liệt kê đủ (gồm test, migration, config, docs cần cập nhật)
- [ ] Đã đối chiếu .devloopflow/errors/ và ghi "Lỗi cũ cần tránh" (hoặc ghi rõ không có)
- [ ] Lệnh lint/typecheck/test/build/coverage/chạy app là lệnh thật của dự án
- [ ] Một agent khác đọc plan này có làm được mà không cần hỏi lại
