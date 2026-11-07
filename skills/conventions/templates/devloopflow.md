# .devloopflow/devloopflow.md
<!-- Sinh bởi /devloopflow:init. Context + cấu hình của dự án này. Mọi fact có path nguồn; chỗ chưa biết ghi CHƯA CÓ NGUỒN. Không ghi secret. -->

- Cập nhật lần cuối: <YYYY-MM-DD>

## 1. Tổng quan
- Dự án làm gì: "<trích nguyên văn>" (<path>:<dòng>) | CHƯA CÓ NGUỒN
- Loại dự án (ứng dụng / thư viện / CLI / monorepo...):
- Người dùng, miền nghiệp vụ, thuật ngữ chính:
- Ngôn ngữ tài liệu / commit / comment:

## 2. Ngôn ngữ và stack
| Ngôn ngữ | Vai trò | Bằng chứng (số file theo đuôi, manifest) |
|---|---|---|

- Framework / thư viện chính (tên + phiên bản nguyên văn, nguồn):
- Runtime và phiên bản yêu cầu:
- Package manager:

## 3. Cấu trúc và kiến trúc
- Cây thư mục chính (cấp 1-3):

| Path | Vai trò | Nguồn |
|---|---|---|

- Điểm vào:
- Phân lớp / kiểu kiến trúc (kèm file ví dụ mỗi lớp):
- Config và cách nạp:

## 4. Module chính
| Module | Path | Vai trò | Phụ thuộc vào module khác |
|---|---|---|---|

(Monorepo: thêm bảng từng package: path, ngôn ngữ, vai trò, lệnh riêng.)

## 5. Dữ liệu và API
- DB, ORM, nơi định nghĩa schema/model, migration, seed:
- Nơi khai báo route, nhóm endpoint chính, auth/phân quyền, format lỗi chung:
- Dịch vụ ngoài (chỉ tên):
- Frontend (router, component, gọi API, state, i18n):

## 6. Lệnh (nguyên văn, kèm nguồn; "chưa chạy thử" nếu chưa chạy)
- cài đặt:
- chạy app (lệnh, URL, port):
- build:
- test (toàn bộ):
- test (một file / một case):
- lint:
- format:
- typecheck:
- coverage:
- migration / seed:

## 7. Test và chất lượng
- Framework test, thư mục, pattern đặt tên, fixture/helper dùng chung:
- Cấu hình lint/format:
- CI (workflow, các bước):
- Hooks (pre-commit...):

## 8. Hạ tầng và môi trường
- Docker / compose / deploy:
- Biến môi trường (chỉ TÊN, từ `.env.example`):

## 9. Quy ước và quy tắc bắt buộc
- <path>:<dòng> — "<nguyên văn>"
- Quy ước ngầm (kèm ≥3 path ví dụ):
- Known gaps / TODO lớn:

## 10. Kiểm AC
- Chạy app để kiểm AC bằng:
- Kiểm API bằng:
- Kiểm UI bằng:
- Dữ liệu / tài khoản test (nếu tài liệu ghi):
- Dọn dữ liệu test bằng:
- File kiểm AC được commit / bị chặn bởi .gitignore (mặc định `.devloopflow/.gitignore` chặn `verify/*/evidence/`; ghi ở đây nếu dự án khác):

## 11. Thư mục làm việc devloopflow (mặc định đều nằm trong `.devloopflow/`; chỉ ghi đè khi dự án cần)
- specs: .devloopflow/specs/
- plans: .devloopflow/plans/
- plan đã duyệt: .devloopflow/approved/
- tasks: .devloopflow/tasks/
- bằng chứng kiểm AC: .devloopflow/verify/
- errors: .devloopflow/errors/
- review (backlog lỗi nhẹ): .devloopflow/review/

## 12. Tài liệu nguồn của dự án
- <path> — <dùng cho việc gì>

## 13. CHƯA CÓ NGUỒN (đã hỏi user?)
- <mục> — <đã hỏi ngày … / chưa hỏi>

## 14. Lịch sử cập nhật (chỉ thêm, không xoá)
- <YYYY-MM-DD> — <mục đã đổi> — <vì sao>
