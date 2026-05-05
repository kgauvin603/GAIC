#!/usr/bin/env bash
set -euo pipefail

APP_HOME="/mnt/apps/GAIC"
PYTHON_BIN="${PYTHON_BIN:-python3.11}"

sudo mkdir -p "$APP_HOME"
sudo chown -R "${USER}:${USER}" "$APP_HOME"
mkdir -p "$APP_HOME/var/audit" "$APP_HOME/var/object-store" "$APP_HOME/var/tmp" "$APP_HOME/logs"

$PYTHON_BIN -m venv "$APP_HOME/.venv"
source "$APP_HOME/.venv/bin/activate"
pip install --upgrade pip
pip install -r "$APP_HOME/requirements-dev.lock"

if [[ ! -f "$APP_HOME/.env" ]]; then
  cp "$APP_HOME/.env.example" "$APP_HOME/.env"
fi

sed -i "s|^APP_HOME=.*|APP_HOME=$APP_HOME|" "$APP_HOME/.env"
sed -i "s|^APP_ENV=.*|APP_ENV=prod|" "$APP_HOME/.env"

python -m app.main --check-config
