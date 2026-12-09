#!/usr/bin/env bash
set -euo pipefail

curl --fail-with-body http://127.0.0.1:8000/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"cox22-mock","messages":[{"role":"user","content":"Hello COX22"}]}'
