#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp ./paper.XXXXXX)
trap 'rm -f "$tmp"' EXIT
pandoc echo-24.md -s -f markdown -t html5 --number-sections --metadata lang=en --css print.css -o "$tmp"
weasyprint "$tmp" ECHO-24.pdf
