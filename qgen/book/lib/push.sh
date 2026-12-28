#!/bin/bash
# lib/push.sh c11-1 "CBSE 11 Mole Concept: NCERT 44, Exemplar 45"
set -e; ch=$1; cd /home/claude/quiz; git config user.name acepoint-chem; git config user.email 351504901+acepoint-chem@users.noreply.github.com
node -e "const s=require('fs').readFileSync('index.html','utf8');require('/opt/node-tools/node_modules/acorn').parse(s.slice(s.indexOf('<script>',s.indexOf('data/jeem-pyq.js'))+8,s.lastIndexOf('</script>')),{ecmaVersion:2022})"
grep -qx "$ch" qgen/book/LIVE 2>/dev/null || echo "$ch" >> qgen/book/LIVE
git add -A; git diff --cached --quiet || git commit -qm "$2"
for try in 1 2 3; do
  git fetch -q origin main
  if ! git merge-base --is-ancestor origin/main HEAD; then   # somebody else pushed: put our chapters on top of their page
    echo "remote moved: rebasing"
    if ! git rebase -q origin/main; then
      [ "$(git diff --name-only --diff-filter=U)" = index.html ] || { echo "OTHER CONFLICTS"; git status --short | head; exit 1; }
      git checkout -q --ours index.html; python3 qgen/book/lib/apppatch.py; while read c; do python3 qgen/book/lib/insert.py $c | tail -1; done < qgen/book/LIVE
      git add -A; GIT_EDITOR=true git rebase --continue | tail -1
    fi
    python3 qgen/book/lib/disp.py $ch /home/claude/shots/$ch | tail -1
  fi
  git push -q origin HEAD:main && break
done
git log -1 --format='pushed %h %s'; [ "$(git rev-parse HEAD)" = "$(git ls-remote origin main | cut -f1)" ] || { echo "PUSH NOT CONFIRMED"; exit 1; }
rm -rf /home/claude/sheets/$ch; python3 qgen/book/lib/sheet.py $ch /home/claude/sheets/$ch $3; sha256sum /home/claude/sheets/$ch/*.xlsx
