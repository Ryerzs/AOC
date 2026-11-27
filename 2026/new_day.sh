#!/usr/bin/env bash
# Usage: new_day.sh N
# Creates Day-N/ next to this script from the Day-/ template, with empty data.txt and test-data.txt.
# The year is this script's folder name. Days 1-25 up to 2024, 1-12 from 2025 on.
# Does nothing if Day-N/ already exists.
set -euo pipefail

YEAR_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
YEAR=$(basename "$YEAR_DIR")
TEMPLATE="$YEAR_DIR/Day-"

if [[ ! $YEAR =~ ^[0-9]{4}$ ]]; then
  echo "error: $YEAR_DIR is not a year folder" >&2; exit 1
fi
if (( YEAR <= 2024 )); then MAX=25; else MAX=12; fi

if [[ $# -ne 1 || ! $1 =~ ^[1-9][0-9]?$ ]] || (( $1 > MAX )); then
  echo "usage: $(basename "$0") N   (N = 1-$MAX for $YEAR)" >&2; exit 1
fi
DAY=$1
DAY_DIR="$YEAR_DIR/Day-$DAY"

if [[ -e $DAY_DIR ]]; then
  echo "$YEAR/Day-$DAY already exists, nothing to do"; exit 0
fi
if [[ ! -f $TEMPLATE/Stars.py ]]; then
  echo "error: template $TEMPLATE/Stars.py not found" >&2; exit 1
fi

cp -r "$TEMPLATE" "$DAY_DIR"
touch "$DAY_DIR/data.txt" "$DAY_DIR/test-data.txt"
echo "Created $YEAR/Day-$DAY"
echo "  cd $DAY_DIR && python Stars.py"
echo "  example: aocd $DAY $YEAR -e   (paste it into test-data.txt)"
