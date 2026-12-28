#!/bin/bash
# wait for the checker's flags file of a chapter
f=/home/claude/work/$1_flags.json; for i in $(seq 1 57); do [ -f $f ] && [ -z "$(find $f -mmin -0.6)" ] && { echo READY; python3 -c "
import json
for x in json.load(open('$f')): print(x['id'],x['field'],x['kind'],'|',x['problem'][:150],'|',x['old'][:60],'=>',(x['new'] or 'NO TEXT')[:90])"; exit 0; }; sleep 10; done; echo "still working"
