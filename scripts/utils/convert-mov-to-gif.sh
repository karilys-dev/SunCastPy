#!/usr/bin/env bash
# Helper script to convert mov videos to gif in order to include clips in README.md
set -eEuo pipefail


INPUT="${1:?Missing input file}"
OUTPUT_DIR="${2:-$(dirname "$INPUT")}"
MOV_FILE="$(basename ${INPUT})"
FILE_NAME="${MOV_FILE%.*}"
OUTPUT_FILE="${OUTPUT_DIR}/${FILE_NAME}.gif"

if ! python3 -c "import static_ffmpeg" >/dev/null 2>&1; then
    TMP_VENV="$(mktemp -d)"
    echo "Creating temp venv at ${TMP_VENV}"
    trap 'rm -rf "$TMP_VENV"' EXIT

    python3 -m venv "$TMP_VENV"
    source ${TMP_VENV}/bin/activate

    echo "Installing static-ffmpeg" >&2
    pip3 install -q static-ffmpeg
fi    

echo "Converting ${INPUT} to ${OUTPUT_FILE}"

static_ffmpeg \
  -i ${INPUT} \
  -vf "fps=12,scale=640:-1:flags=lanczos,split[s0][s1];[s0]palettegen[p];[s1][p]paletteuse"  \
  ${OUTPUT_FILE}

echo "File saved to ${OUTPUT_FILE}"