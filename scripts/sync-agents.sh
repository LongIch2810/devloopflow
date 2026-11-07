#!/usr/bin/env bash
# Nguồn duy nhất của prompt vai trò là skills/<skill>/role.md.
# agents/<vai-trò>.md (cho Claude Code) là bản sao; sửa role.md rồi chạy script này.
set -euo pipefail
cd "$(dirname "$0")/.."
copy() { cp "skills/$1/role.md" "agents/$2.md"; }
copy explore explorer
copy write-spec spec-reviewer
copy write-plan planner
copy audit-plan plan-auditor
copy tdd-task tdd
copy review-code code-reviewer
copy verify-ac ac-verifier
echo "Đã đồng bộ 7 agent."
