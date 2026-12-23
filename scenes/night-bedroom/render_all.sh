#!/bin/bash
# Renders the whole film, one Blender at a time. Run again to resume: finished frames are skipped.
cd "$(dirname "$0")"; B=${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}
[ -f hands.npz ] || python3 hand.py; [ -f poses/open.npz ] || python3 hand2.py; [ -f act1.npz ] || python3 act1.py; [ -f actA.npz ] || python3 actA.py; python3 placeholders.py
$B -b --factory-startup -P film.py -- mem film/memhi 32 75
for s in lap day1 day14 day37 day60 smile email call offer bed; do $B -b --factory-startup -P film.py -- $s film/full 40 67; done
echo done $(ls film/full/f????.png | wc -l)
