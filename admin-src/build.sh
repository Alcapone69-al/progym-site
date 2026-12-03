#!/bin/sh
# Builds the shop dashboard in Portuguese (/admin/) and English (/en/admin/).
set -e
cd "$(dirname "$0")"
python3 tools/en.py
npx tsc -b
npx vite build
ADMIN_LANG=en npx vite build
