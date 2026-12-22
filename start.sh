#!/usr/bin/env bash
# 1-command start: runs every Python solution on the examples printed in its own problem description.
# Needs uv (https://docs.astral.sh/uv/), which fetches Python and the 1 pinned package itself.
set -euo pipefail
cd "$(dirname "$0")"
command -v uv >/dev/null || { echo "Install uv first: https://docs.astral.sh/uv/getting-started/installation/" >&2; exit 1; }
exec uv run --no-project --python 3.12 --with sortedcontainers==2.4.0 python scripts/run_examples.py "$@"
