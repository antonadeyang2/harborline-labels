"""Print a label."""
import os

from flask import Flask, request

app = Flask(__name__)


@app.route("/print")
def print_label():
    printer = request.args.get("printer", "")
    os.system("lp label.txt -d " + printer)
    return "printed"
