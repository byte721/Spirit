#!/bin/bash
# Spin up backend in dev mode
cd "$(dirname "$0")/../backend"
exec uvicorn spirit.api.app:create_app --factory --reload --port 8000
