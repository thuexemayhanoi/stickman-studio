#!/bin/sh
# Commit + push đúng các đường dẫn đã nêu, có khóa để nhiều tác nhân dùng chung một cây làm việc.
#   historical/tools/commit.sh "thông điệp" đường_dẫn [đường_dẫn...]
set -e
BRANCH=studio/historical-cinema-v1
cd "$(git rev-parse --show-toplevel)"
[ "$(git branch --show-current)" = "$BRANCH" ] || { echo "sai nhánh, cần $BRANCH" >&2; exit 1; }
MSG=$1; shift
[ $# -gt 0 ] || { echo "thiếu đường dẫn" >&2; exit 2; }
exec 9>.git/historical-commit.lock
flock 9
git add -- "$@"
git diff --cached --quiet -- "$@" && { echo "không có thay đổi"; exit 0; }
git commit -q -m "$MSG

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_013UkT9tyCVsxjWAG127ezKj" -- "$@"
for wait in 2 4 8 16 0; do
  git push -q -u origin "$BRANCH" && { git log --oneline -1; exit 0; }
  sleep $wait
done
echo "push lỗi, commit vẫn còn ở máy" >&2; exit 1
