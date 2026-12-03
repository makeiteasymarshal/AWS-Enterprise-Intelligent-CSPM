#!/usr/bin/env bash
set -euo pipefail
python -m ruff check src tests
python -m bandit -q -r src
python -m pytest -q
terraform -chdir=infrastructure/lab fmt -check -recursive
terraform -chdir=infrastructure/lab init -backend=false
terraform -chdir=infrastructure/lab validate
