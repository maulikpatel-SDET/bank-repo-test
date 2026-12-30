#!/usr/bin/env bash
# Copies one step into your test repo.  Usage: ./use-step.sh 1|2 /path/to/your/repo
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"; repo="${2:?Give the path of your test repo}"
[ -d "$repo/.git" ] || { echo "$repo is not a git repo."; exit 1; }
case "${1:-}" in
  1) cp -r "$here/step1-rsa/." "$repo/";;
  2) cp -r "$here/step2-pqc/." "$repo/"; rm -f "$repo/keys/payment_private.pem" "$repo/certs/weak1024.pem";;
  *) echo "First value must be 1 or 2."; exit 1;;
esac
echo "Step $1 copied. Now run these in $repo:"; echo "  git add -A && git commit -m \"step $1\" && git push"
