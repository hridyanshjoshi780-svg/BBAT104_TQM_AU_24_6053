#!/bin/bash
# Run the BBAT104 TQM Library Management System.
set -e

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd )"
cd "$DIR"

if [ -f "$DIR/.env" ]; then
    set -a
    . "$DIR/.env"
    set +a
fi

PYTHON="$DIR/.venv/bin/python"
if [ ! -f "$PYTHON" ]; then
    PYTHON="python3"
fi

echo "Starting BBAT104 Library Management System..."
exec "$PYTHON" "$DIR/app.py" "$@"
