#!/usr/bin/env bash
# One-time setup for the renderer in a fresh session. Idempotent. Run from anywhere.
# 1) npm install (Playwright from npm)  2) a Chromium for Playwright.
# This environment blocks Playwright's own download host (cdn.playwright.dev), so the browser is
# copied out of Microsoft's official Playwright image (mcr.microsoft.com/playwright) instead.
# On a normal machine `npx playwright install --with-deps chromium` is enough.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
DEST="${TOWERING_PW_BROWSERS:-/home/user/thirdparty/ms-playwright}"
cd "$HERE"
[ -d node_modules/playwright ] || npm ci --no-audit --no-fund || npm i --no-audit --no-fund
PWV="$(node -p "require('./node_modules/playwright/package.json').version")"
if ls "$DEST" 2>/dev/null | grep -q '^chromium'; then echo "browsers already in $DEST"; exit 0; fi
if env -u PLAYWRIGHT_DOWNLOAD_HOST -u PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD PLAYWRIGHT_BROWSERS_PATH="$DEST" npx playwright install chromium 2>/dev/null; then
  echo "installed chromium into $DEST"; exit 0
fi
echo "download blocked; copying browsers from mcr.microsoft.com/playwright:v$PWV-noble"
mkdir -p "$DEST"
sudo docker pull "mcr.microsoft.com/playwright:v$PWV-noble"
CID="$(sudo docker create "mcr.microsoft.com/playwright:v$PWV-noble")"
for d in $(sudo docker run --rm "mcr.microsoft.com/playwright:v$PWV-noble" ls /ms-playwright | grep -E '^(chromium|ffmpeg)'); do
  sudo docker cp "$CID:/ms-playwright/$d" "$DEST/"
done
sudo docker rm "$CID" >/dev/null
sudo chown -R "$(id -u):$(id -g)" "$DEST"
echo "browsers ready in $DEST"
