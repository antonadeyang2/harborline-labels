"""Printer status for the label service."""
import os

from flask import Flask, request

app = Flask(__name__)


@app.route("/printer_status")
def printer_status():
    name = request.args.get("name", "")
    os.system("lpstat -p " + name)
    return "done"
