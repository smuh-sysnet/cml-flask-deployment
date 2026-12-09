#!/bin/bash
set -e

APP_DIR="/home/cisco/flask_deployment"
VENV_DIR="$APP_DIR/venv"

mkdir -p "$APP_DIR/logs"
sudo apt-get update -y
sudo apt-get install -y python3-venv python3-pip git

if [ ! -d "$VENV_DIR" ]; then
    python3 -m venv "$VENV_DIR"
fi

source "$VENV_DIR/bin/activate"
pip install --upgrade pip
pip install -r "$APP_DIR/flask_app/requirements.txt"
pip install -r "$APP_DIR/flask_app_login/requirements.txt"
deactivate
