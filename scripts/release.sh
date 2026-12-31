#!/usr/bin/env bash
# Release devloopflow: kiểm tài liệu, nâng version ở các manifest, commit, push, tag, GitHub Release.
#
# Dùng:  scripts/release.sh <version> "<mô tả ngắn>" [--notes-file <file>] [--dry-run]
# Ví dụ: scripts/release.sh 0.3.9 "memory làm bản đồ"
#
# - Phải đứng ở nhánh main; mọi thay đổi chưa commit được đưa vào commit release (git add -A).
# - Chạy scripts/check-docs.py trước; lỗi thì dừng, không đổi gì.
# - Ghi chú release: --notes-file nếu có, không thì liệt kê tiêu đề commit từ tag gần nhất.
# - Biến môi trường RELEASE_TRAILER (tuỳ chọn): dòng thêm cuối commit, ví dụ "Co-Authored-By: Tên <email>".
# - --dry-run: chỉ kiểm và in việc sẽ làm, không sửa file, không commit, không push.
set -euo pipefail

cd "$(dirname "$0")/.."

VERSION="${1:-}"
TITLE="${2:-}"
shift 2 || true
NOTES_FILE=""
DRY=0
while [ $# -gt 0 ]; do
  case "$1" in
    --notes-file) NOTES_FILE="${2:-}"; shift 2 ;;
    --dry-run) DRY=1; shift ;;
    *) echo "Tham số lạ: $1" >&2; exit 2 ;;
  esac
done

if ! [[ "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || [ -z "$TITLE" ]; then
  echo "Dùng: scripts/release.sh <x.y.z> \"<mô tả ngắn>\" [--notes-file <file>] [--dry-run]" >&2
  exit 2
fi

BRANCH="$(git rev-parse --abbrev-ref HEAD)"
[ "$BRANCH" = "main" ] || { echo "Phải ở nhánh main (đang ở $BRANCH)" >&2; exit 1; }

CUR="$(sed -n 's/.*"version": *"\([0-9.]*\)".*/\1/p' .claude-plugin/plugin.json | head -1)"
[ -n "$CUR" ] || { echo "Không đọc được version hiện tại" >&2; exit 1; }
[ "$CUR" != "$VERSION" ] || { echo "Version $VERSION đã là version hiện tại" >&2; exit 1; }
if git rev-parse -q --verify "refs/tags/v$VERSION" >/dev/null; then
  echo "Tag v$VERSION đã tồn tại" >&2; exit 1
fi

echo "== Kiểm tài liệu"
PY=""
for c in python3 python py; do
  if command -v "$c" >/dev/null 2>&1 && "$c" -c "" >/dev/null 2>&1; then PY="$c"; break; fi
done
[ -n "$PY" ] || { echo "Không tìm thấy Python chạy được" >&2; exit 1; }
"$PY" -I scripts/check-docs.py

PREV_TAG="$(git describe --tags --abbrev=0 2>/dev/null || true)"
if [ -n "$NOTES_FILE" ]; then
  NOTES="$(cat "$NOTES_FILE")"
else
  RANGE="${PREV_TAG:+$PREV_TAG..}HEAD"
  NOTES="## Thay đổi so với ${PREV_TAG:-lần đầu}

$(git log --no-merges --pretty='- %s' "$RANGE")

$TITLE"
fi
NOTES="$NOTES

## Cập nhật

Claude Code: \`/plugin marketplace update devloopflow-dev\`, \`/plugin update devloopflow@devloopflow-dev\`, \`/reload-plugins\`

Codex: \`codex plugin marketplace upgrade devloopflow-dev\`, \`codex plugin add devloopflow@devloopflow-dev\`

OpenCode: cập nhật bản repo nguồn bằng \`git pull\` rồi nạp lại config/khởi động lại phiên (skill copy vào \`.opencode/skills/\` thì copy lại bản mới)"

echo "== Sẽ làm: $CUR -> $VERSION (tag v$VERSION, tiêu đề: $TITLE)"
git status --short
if [ "$DRY" = 1 ]; then
  echo "== Ghi chú release (dry-run):"; echo "$NOTES"; echo "== Dry-run: không đổi gì."; exit 0
fi

echo "== Nâng version"
sed -i "s/\"version\": \"$CUR\"/\"version\": \"$VERSION\"/" \
  .claude-plugin/plugin.json .claude-plugin/marketplace.json .codex-plugin/plugin.json .antigravity-plugin/plugin.json
"$PY" -I scripts/check-docs.py

echo "== Commit, push, tag"
git add -A
if [ -n "${RELEASE_TRAILER:-}" ]; then
  git commit -q -m "Release v$VERSION: $TITLE" -m "$RELEASE_TRAILER"
else
  git commit -q -m "Release v$VERSION: $TITLE"
fi
git push origin main
git tag -a "v$VERSION" -m "Release v$VERSION"
git push origin "v$VERSION"

echo "== GitHub Release"
gh release create "v$VERSION" --title "v$VERSION" --latest --notes "$NOTES"
echo "Xong: v$VERSION"
