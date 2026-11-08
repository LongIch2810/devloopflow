# Danh sách khảo sát khi init

Mọi mục đọc từ file thật, ghi path. Phân chỗ ghi: mục 1 đến 4 và 6 là thông tin chung, chỉ dùng để tạo `AGENTS.md`/`CLAUDE.md` khi dự án chưa có (không chép vào `devloopflow.md`). Mục 5, 7, 8, 9 là phần riêng cho quy trình, ghi vào `.devloopflow/devloopflow.md`. Thiếu thì `CHƯA CÓ NGUỒN`. Bỏ qua thư mục sinh ra hoặc phụ thuộc (`node_modules`, `vendor`, `dist`, `build`, `target`, `.venv`, `__pycache__`, `.next`, `bin`, `obj`).

## 1. Nhận diện loại dự án
- Một ứng dụng, thư viện, CLI, plugin, hay monorepo (workspaces: `pnpm-workspace.yaml`, `turbo.json`, `nx.json`, `lerna.json`, `package.json#workspaces`, `go.work`, `Cargo.toml [workspace]`)? Monorepo thì lập bảng từng package: path, ngôn ngữ, vai trò, lệnh riêng.
- Backend, frontend, mobile, dịch vụ nền, hạ tầng, tài liệu thuần?

## 2. Ngôn ngữ và stack
- Manifest: `package.json`, `tsconfig*.json`, `pyproject.toml`, `setup.py`, `requirements*.txt`, `Pipfile`, `go.mod`, `Cargo.toml`, `pom.xml`, `build.gradle*`, `composer.json`, `Gemfile`, `*.csproj`/`*.sln`, `mix.exs`, `pubspec.yaml`, `Package.swift`, `CMakeLists.txt`, `Makefile`.
- Ngôn ngữ: đếm file theo đuôi (số thật), chia theo thư mục chính.
- Framework, ORM, thư viện test, thư viện UI, thư viện state: từ dependencies (tên và phiên bản nguyên văn).
- Phiên bản runtime yêu cầu: `engines`, `.nvmrc`, `.python-version`, `.tool-versions`, `go` trong `go.mod`, `rust-toolchain`.
- Package manager: lockfile nào có (`pnpm-lock.yaml`, `yarn.lock`, `package-lock.json`, `poetry.lock`, `uv.lock`...).

## 3. Cấu trúc và kiến trúc
- Cây thư mục cấp 1-3 của phần mã nguồn; vai trò từng thư mục (chỉ khi đọc code/tài liệu xác nhận).
- Điểm vào: `main`, `index`, `app`, `server`, `cmd/`, `bin`, scripts khởi động, `Procfile`.
- Phân lớp: controller/route → service → repository/model, hoặc feature-folder, hoặc MVC, hoặc hexagonal. Chỉ ghi khi thấy trong code; dẫn 1-2 file ví dụ của mỗi lớp.
- Module/feature chính: liệt kê từng module với path và 1 câu vai trò (từ code hoặc docs).
- Phụ thuộc giữa module: import chính giữa các module (đọc import, không đoán).
- Config: file config, cách nạp (env, file), profile dev/test/prod.

## 4. Dữ liệu và API
- DB: loại, ORM, nơi định nghĩa schema/model, thư mục migration, seed, cách chạy migration.
- API: nơi khai báo route, danh sách nhóm endpoint chính, cách auth/phân quyền (middleware, guard, decorator), format lỗi chung, OpenAPI/Swagger/GraphQL schema nếu có.
- Dịch vụ ngoài: queue, cache, storage, email, thanh toán, SDK bên thứ ba (từ dependencies và config, chỉ TÊN).
- Frontend: router, thư mục page/component, cách gọi API, quản lý state, design system, i18n.

## 5. Test, chất lượng, CI
- Framework test, thư mục test, pattern đặt tên, fixture/mock/helper dùng chung.
- Lệnh: cài đặt, chạy app, build, test (toàn bộ, một file, một case), lint, format, typecheck, coverage, migration. Nguồn: `scripts`, Makefile, README, CI.
- Cấu hình lint/format: `.eslintrc*`, `eslint.config.*`, `.prettierrc*`, `ruff`, `flake8`, `mypy`, `.editorconfig`, `golangci`.
- CI: `.github/workflows/`, `.gitlab-ci.yml`, `Jenkinsfile`... các bước và lệnh chạy.
- Hooks: `.husky/`, `.pre-commit-config.yaml`, `lefthook`.

## 6. Hạ tầng và môi trường
- `Dockerfile`, `docker-compose*`, `k8s/`, `terraform/`, `serverless.yml`, `vercel.json`, `fly.toml`.
- `.env.example`, `.env.sample`: chỉ TÊN biến (không giá trị), nhóm theo mục đích nếu rõ.
- Cổng, URL chạy local.

## 7. Tài liệu và quy ước
- `CLAUDE.md`, `AGENTS.md`, `README*`, `CONTRIBUTING*`, `docs/`, `ADR`, `CHANGELOG`, PRD/spec/plan: đọc đầy đủ phần liên quan, trích quy tắc nguyên văn (path:dòng).
- Quy ước ngầm thấy lặp lại trong code (đặt tên, xử lý lỗi, log, cấu trúc test): chỉ ghi nếu thấy ở ít nhất 3 chỗ, dẫn path các chỗ đó; không chắc thì để vào câu hỏi cho user.
- Ngôn ngữ của tài liệu, commit message, comment (từ mẫu thật).
- Chỗ dễ sai, known gaps, TODO/FIXME lớn (từ docs hoặc grep), ghi path.

## 8. Cho kiểm AC
- Cách chạy app, URL, tài khoản/dữ liệu test (chỉ nếu tài liệu ghi), cách kiểm API (curl, file `.http`, Postman, test e2e), cách kiểm UI (Playwright/Cypress/thủ công), cách dọn dữ liệu test.
- Lệnh tuyệt đối không được chạy khi kiểm (deploy, ghi DB production, gọi dịch vụ ngoài có phí, xoá dữ liệu thật): lấy từ tài liệu, không có thì để vào câu hỏi cho user.

## 9. Cho review và bản đồ tài liệu
- Module nhạy cảm (auth, thanh toán, dữ liệu người dùng, quyền): path và vì sao (từ code hoặc tài liệu).
- Quy tắc migration và đổi dữ liệu/API đã có trong tài liệu (thứ tự, đường lùi); nơi khai báo hợp đồng dữ liệu và API; format lỗi chung.
- Known gaps, TODO/FIXME lớn (để reviewer không báo lại như lỗi mới).
- Bản đồ tài liệu nguồn: mỗi tài liệu chuẩn cho loại quy tắc nào (nghiệp vụ, API, quyền, test, vận hành) và thứ tự ưu tiên khi mâu thuẫn; thứ tự không có trong tài liệu thì hỏi user, không tự chọn.
