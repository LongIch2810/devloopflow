# .devloopflow/devloopflow.md
<!-- Sinh bởi /devloopflow:init. Cấu hình RIÊNG cho quy trình devloopflow của dự án này: lệnh đầy đủ, cách kiểm AC, cách viết test, chỗ rủi ro, bản đồ tài liệu nguồn. KHÔNG chép lại phần giới thiệu chung (dự án làm gì, stack, cấu trúc, module): phần đó ở AGENTS.md / CLAUDE.md, file này chỉ trỏ tới. Mọi fact có path nguồn; chỗ chưa biết ghi CHƯA CÓ NGUỒN. Không ghi secret. -->

- Cập nhật lần cuối: <YYYY-MM-DD>

## 1. Liên kết với tài liệu chung
- Giới thiệu chung (dự án làm gì, stack, cấu trúc, module): `AGENTS.md`, `CLAUDE.md`, `README` (path thật; file nào không có thì ghi "Không có")
- Loại dự án (ứng dụng / thư viện / CLI / monorepo...):
- Monorepo: bảng từng package (path, ngôn ngữ, vai trò, lệnh riêng của package):

## 2. Lệnh cho quy trình (nguyên văn, kèm nguồn; "chưa chạy thử" nếu chưa chạy)
- cài đặt:
- chạy app (lệnh, URL, port):
- build:
- test (TOÀN BỘ; lệnh bước 7 và `tdd` dùng để kiểm hồi quy):
- test (một file / một case):
- lint:
- format:
- typecheck:
- coverage (kèm ngưỡng tối thiểu của dự án nếu có):
- migration / seed:

## 3. Cách kiểm AC thật (cho `ac-verifier`)
- Chạy app để kiểm AC bằng:
- Kiểm API bằng:
- Kiểm UI bằng:
- Dữ liệu / tài khoản test (chỉ TÊN và nơi tài liệu ghi, không ghi mật khẩu hay token):
- Dọn dữ liệu test bằng:
- Lệnh TUYỆT ĐỐI KHÔNG được chạy khi kiểm (deploy, ghi DB production, gọi dịch vụ ngoài có phí, xoá dữ liệu thật):
- File kiểm AC được commit / bị chặn bởi .gitignore (mặc định `.devloopflow/.gitignore` chặn `verify/*/evidence/`; ghi ở đây nếu dự án khác):

## 4. Cách viết test của dự án (cho `tdd`)
- Framework test, thư mục đặt test, pattern đặt tên:
- Fixture / helper / factory dùng chung (path):
- Mock đúng biên ở đâu (DB, HTTP, thời gian...) và chỗ nào KHÔNG được mock:
- Test cấp nào dùng cho loại việc nào (unit / integration / e2e):
- CI (workflow, các bước) và hooks (pre-commit...) ảnh hưởng tới test:

## 5. Chỗ rủi ro và quy tắc review riêng (cho `code-reviewer`)
- Module nhạy cảm (auth, thanh toán, dữ liệu người dùng...): path + vì sao:
- Hợp đồng dữ liệu và API cần giữ (nơi khai báo route/schema, format lỗi chung, quy tắc phân quyền):
- Quy tắc migration / đổi dữ liệu (thứ tự, đường lùi, dữ liệu cũ):
- Việc mặc định chấm Medium trở lên ở dự án này:
- Known gaps / TODO lớn đã biết (để reviewer không báo lại như lỗi mới):

## 6. Bản đồ tài liệu nguồn (cho `explorer`, `ac-verifier`)
| Path | Là tài liệu chuẩn cho loại quy tắc nào | Ưu tiên (1 = cao nhất) |
|---|---|---|

- Khi các tài liệu mâu thuẫn nhau: thứ tự theo cột "Ưu tiên"; chưa có thứ tự thì ghi CHƯA CÓ NGUỒN và hỏi user, không tự chọn.

## 7. Thư mục làm việc devloopflow (mặc định đều nằm trong `.devloopflow/`; chỉ ghi đè khi dự án cần)
- specs: .devloopflow/specs/
- plans: .devloopflow/plans/
- plan đã duyệt: .devloopflow/approved/
- tasks: .devloopflow/tasks/
- bằng chứng kiểm AC: .devloopflow/verify/
- errors: .devloopflow/errors/
- review (backlog lỗi nhẹ): .devloopflow/review/

## 8. CHƯA CÓ NGUỒN (đã hỏi user?)
- <mục> — <đã hỏi ngày … / chưa hỏi>

## 9. Lịch sử cập nhật (chỉ thêm, không xoá)
- <YYYY-MM-DD> — <mục đã đổi> — <vì sao>
