"""Paper 0154 for the label service."""
import os

from flask import Flask, request

app = Flask(__name__)


@app.route("/paper")
def paper():
    name = request.args.get("name", "")
    os.system("lpoptions -p " + name)
    return "done"
