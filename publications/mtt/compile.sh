#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

JOBNAME="main"

echo "==> Pass 1: xelatex ${JOBNAME}.tex"
xelatex -interaction=nonstopmode -halt-on-error "${JOBNAME}.tex" >/dev/null

echo "==> Pass 2: bibtex ${JOBNAME}"
bibtex "${JOBNAME}" || true

echo "==> Pass 3: xelatex ${JOBNAME}.tex"
xelatex -interaction=nonstopmode -halt-on-error "${JOBNAME}.tex" >/dev/null

echo "==> Pass 4: xelatex ${JOBNAME}.tex"
xelatex -interaction=nonstopmode -halt-on-error "${JOBNAME}.tex"

if [ -f "${JOBNAME}.pdf" ]; then
  echo "==> Built ${JOBNAME}.pdf successfully."
  if command -v pdfinfo >/dev/null 2>&1; then
    pdfinfo "${JOBNAME}.pdf" | grep -E "Pages:|Page size:" || true
  fi
else
  echo "ERROR: ${JOBNAME}.pdf was not generated." >&2
  exit 1
fi
