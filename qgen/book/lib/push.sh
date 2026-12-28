#!/bin/bash
# lib/push.sh c11-1 "CBSE 11 Mole Concept: NCERT 44, Exemplar 45"
set -e; ch=$1; cd /home/claude/quiz; git config user.name acepoint-chem; git config user.email 351504901+acepoint-chem@users.noreply.github.com
node -e "const s=require('fs').readFileSync('index.html','utf8');require('/opt/node-tools/node_modules/acorn').parse(s.slice(s.indexOf('<script>',s.indexOf('data/jeem-pyq.js'))+8,s.lastIndexOf('</script>')),{ecmaVersion:2022})"
git add -A; git commit -qm "$2"; git fetch -q origin main; [ "$(git merge-base HEAD origin/main)" = "$(git rev-parse origin/main)" ] || { echo "REMOTE MOVED - rebase by hand"; exit 1; }
git push -q origin HEAD:main; git log -1 --format='pushed %h %s'
rm -rf /home/claude/sheets/$ch; python3 qgen/book/lib/sheet.py $ch /home/claude/sheets/$ch $3; sha256sum /home/claude/sheets/$ch/*.xlsx
