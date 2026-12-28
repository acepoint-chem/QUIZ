#!/bin/bash
f="$1"; b=$(basename "$f" .pdf); d=$(mktemp -d); pdftoppm -r 170 -gray "$f" $d/p; : > "ocr/$b.txt"
for p in $(ls $d/p*.pgm); do OMP_THREAD_LIMIT=1 tesseract $p - -l eng --psm 6 2>/dev/null >> "ocr/$b.txt"; printf '\f' >> "ocr/$b.txt"; done; rm -r $d
