"""Printers of one room, for the label service."""
import os

from flask import Flask, request

app = Flask(__name__)


@app.route("/printer_room")
def printer_room():
    name = request.args.get("name", "")
    os.system("lpstat -p " + name)
    return "done"
