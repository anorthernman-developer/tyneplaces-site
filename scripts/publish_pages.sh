#!/usr/bin/env bash
# Publish the committed public tree to GitHub Pages (anorthernman-developer/tyneplaces-site).
# Makes one snapshot commit of HEAD's tree on top of the Pages branch and does a normal
# (fast-forward) push. Never force-pushes. Run from /workspace/tyneplaces-site after committing.
set -euo pipefail
MSG="${1:-Publish $(TZ=Europe/London date +%F)}"
git remote get-url pages >/dev/null 2>&1 || git remote add pages https://github.com/anorthernman-developer/tyneplaces-site.git
git fetch -q pages main 2>/dev/null || true
TREE=$(git rev-parse 'HEAD^{tree}')
PARENT=$(git rev-parse -q --verify refs/remotes/pages/main || true)
if [ -n "$PARENT" ] && [ "$(git rev-parse "$PARENT^{tree}")" = "$TREE" ]; then echo "Pages already up to date"; exit 0; fi
export GIT_AUTHOR_NAME="TynePlaces" GIT_AUTHOR_EMAIL="223632708+anorthernman-developer@users.noreply.github.com"
export GIT_COMMITTER_NAME="$GIT_AUTHOR_NAME" GIT_COMMITTER_EMAIL="$GIT_AUTHOR_EMAIL"
C=$(git commit-tree "$TREE" ${PARENT:+-p "$PARENT"} -m "$MSG")
git push pages "$C:refs/heads/main"
echo "Pushed $C to Pages"
