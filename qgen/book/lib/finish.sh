#!/bin/bash
# lib/finish.sh c11-1 "name"  : fixes -> check -> insert -> display test -> commit+push -> Drive xlsx in /home/claude/sheets/<ch>
set -e; ch=$1; cd /home/claude/quiz/qgen/book
[ -f /home/claude/work/${ch}_flags.json ] && [ ! -f /home/claude/work/${ch}_done ] && python3 lib/apply.py $ch /home/claude/work/${ch}_flags.json && touch /home/claude/work/${ch}_done
python3 lib/check.py $ch | tail -12; python3 lib/insert.py $ch | tail -2
python3 lib/disp.py $ch /home/claude/shots/$ch $3 | tail -12
