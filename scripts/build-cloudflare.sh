#!/usr/bin/env bash
# Run from the repository root in a clean Workers Builds checkout.
set -euo pipefail
cd website
npm ci
original=$(mktemp)
cp src/data/live.json "$original"
trap 'cp "$original" src/data/live.json; rm -f "$original"' EXIT
printf '%s\n' '{"url":"https://study-ops.ankit-parekh.dev/"}' > src/data/live.json
npm run build
node ../desktop/scripts/library.mjs dist/library
test -s dist/library/library.json
grep -Fq 'href="https://study-ops.ankit-parekh.dev/"' dist/index.html
test -s dist/404.html
