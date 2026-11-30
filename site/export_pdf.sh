#!/bin/sh
# Print the web edition to a tagged, bookmarked PDF with headless Chrome (print styles in src/style.css).
set -e
here="$(cd "$(dirname "$0")" && pwd)"
chrome="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
"$chrome" --headless=new --disable-gpu --no-pdf-header-footer --export-tagged-pdf --generate-pdf-document-outline \
  --virtual-time-budget=8000 --print-to-pdf="$here/part-1-content.pdf" "file://$here/index.html" 2>/dev/null
echo "wrote $here/part-1-content.pdf"
