#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
: "${LMP:=lmp}"
if [ ! -s ffield.reax.CHONZrNiY ]; then
  echo "Missing ffield.reax.CHONZrNiY. See README.md." >&2
  exit 1
fi
exec "$LMP" "$@" -in in.cvhd_single_ch4
