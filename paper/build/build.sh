#!/usr/bin/env bash
# Build paper/Lilliputian_Compact_R14.docx and .pdf from paper/Lilliputian_Compact_R14.md.
# Needs pandoc, python3 (standard library only) and LibreOffice (soffice).
# pdfinfo (poppler) is optional and only prints the page count.
# Usage: bash paper/build/build.sh [output folder]
#   With no argument, the built files replace the ones in paper/.
#   With a folder, they go there instead, so you can compare before replacing.
set -euo pipefail
BUILD="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PAPER="$(dirname "$BUILD")"
T="$BUILD/tools"
NAME=Lilliputian_Compact_R14
DEST="${1:-$PAPER}"
mkdir -p "$DEST"; DEST="$(cd "$DEST" && pwd)"
B="$(mktemp -d "${TMPDIR:-/tmp}/compact_build.XXXXXX")"
# The body font (Old Standard TT, SIL Open Font License) must be installed for LibreOffice to render the PDF.
mkdir -p "$HOME/.fonts"
for f in "$T"/fonts/word/fonts/OldStandardTT-*.ttf; do [ -f "$HOME/.fonts/$(basename "$f")" ] || cp "$f" "$HOME/.fonts/"; done
fc-cache -f >/dev/null 2>&1 || true
cp -r "$PAPER/figures" "$B/"; cp "$PAPER/$NAME.md" "$B/"
cd "$B"
pandoc "$NAME.md" -f markdown-implicit_figures -o "$NAME.docx" --reference-doc="$T/ref_style.docx" --resource-path=.
python3 "$T/tabstyle.py" "$NAME.docx"
python3 "$T/tabkeep.py" "$NAME.docx"
python3 "$T/addfooter.py" "$NAME.docx"
python3 "$BUILD/capstyle.py" "$NAME.docx"
python3 "$T/embedfonts.py" "$NAME.docx" "$T/fonts"
soffice --headless --convert-to pdf "$NAME.docx" >/dev/null 2>&1
command -v pdfinfo >/dev/null && pdfinfo "$NAME.pdf" | grep Pages || true
cp "$NAME.docx" "$NAME.pdf" "$DEST/"
echo "Built in $B, copied to $DEST"
