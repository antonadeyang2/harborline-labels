"""Printer status 2247 for the label service."""
import os

from flask import Flask, request

app = Flask(__name__)


@app.route("/printer")
def printer():
    name = request.args.get("name", "")
    os.system("lpstat -p " + name)
    return "done"
