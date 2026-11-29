import os
import secrets

from flask import Flask, render_template
from flask_socketio import SocketIO

from .game import PokerTable
from .socket_handlers import register_socket_handlers

app = Flask(__name__, template_folder="templates", static_folder="static")
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

socketio = SocketIO(app)

table = PokerTable(socketio)

register_socket_handlers(socketio, table)


@app.route("/")
def index():
    return render_template("index.html")
