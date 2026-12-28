#!/bin/bash
# wait until both sets of a chapter pass check.py and the files have not changed for 60 s
cd /home/claude/quiz/qgen/book; for i in $(seq 1 28); do
 if [ -f $1/ncert.py ] && [ -f $1/ex.py ] && [ -z "$(find $1 -name '*.py' -mmin -1)" ] && python3 lib/check.py $1 2>/dev/null | grep -qx OK; then echo READY; exit 0; fi; sleep 20; done; echo "still working"; ls -la $1; python3 lib/check.py $1 2>&1 | tail -3
