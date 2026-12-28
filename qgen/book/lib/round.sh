#!/bin/bash
# lib/round.sh ch "commit message" : finish + push + montage of the first shots -> /tmp/<ch>.png
cd /home/claude/quiz/qgen/book; ch=$1; lib/finish.sh $ch "" "$3" | grep -v '^look' > /tmp/$ch.log 2>&1; cat /tmp/$ch.log
grep -q '^DISPLAY OK' /tmp/$ch.log && lib/push.sh $ch "$2" $4 2>&1 | grep -v '^remote'
python3 lib/montage.py $ch /tmp/$ch.png $(for i in ${3//,/ }; do echo ${i#$ch-}_phone_a; done)
