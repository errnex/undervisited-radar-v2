#!/bin/sh
# Run main.py on all 13 dev cases through the official checker.
KIT="$HOME/workspace/makefun/undervisited-radar-kit/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4-kit"
TMP="$(mktemp -d)"
mkdir -p "$TMP/in" "$TMP/out"
for c in ex1 p01 p02 p03 p04 p05 p06 p07 p08 p09 p10 p11 p12; do
  rm -f "$TMP/in/"*.in "$TMP/out/"*.out
  cp "$KIT/examples/input/$c.in" "$TMP/in/"
  MAKEFUN_INPUT_DIR="$TMP/in" MAKEFUN_OUTPUT_DIR="$TMP/out" python3 main.py
  printf '%s: ' "$c"
  node "$KIT/examples/reference/checker/pack/main.ts" \
    "$KIT/examples/input/$c.in" "$KIT/examples/reference/$c.out" "$TMP/out/$c.out"
done
rm -rf "$TMP"
