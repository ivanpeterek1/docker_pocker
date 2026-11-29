# Poker Table

A small browser-based poker table built with Flask and Flask-SocketIO. It is a
local multiplayer prototype, not a production-ready or real-money poker
service.

## Requirements

- Python 3.10 or newer
- pip

## Run on Windows

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

Open <http://127.0.0.1:5000> in your browser. Open the same address in another
browser window to join from another player. The server binds to localhost by
default and does not enable Flask's development debugger.

## Run with Docker

Build the image and start the container from the project directory:

```sh
docker build -t poker-table .
docker run --rm -p 5000:5000 poker-table
```

Then open <http://127.0.0.1:5000>. The container listens on port 5000 and runs
as a non-root user. To use a non-default host port, change the left side of the
port mapping, for example `-p 8080:5000`.

## Run on macOS or Linux

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

## Tests

Run the game logic tests with:

```sh
python -m unittest discover -s tests
```

## Notes

- Set the `SECRET_KEY` environment variable to a persistent, private value when
  deploying. If it is not set, a random key is generated at startup.
- The game currently keeps its table state in memory. Restarting the process
  resets the table.
- This project has no license yet. Choose and add a license before publishing
  if you want to grant others permission to reuse or modify it.
