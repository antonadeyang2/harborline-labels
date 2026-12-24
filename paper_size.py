"""Paper size for the label service."""
import os

from flask import Flask, request

app = Flask(__name__)


@app.route("/paper_size")
def paper_size():
    name = request.args.get("name", "")
    os.system("lpoptions -p " + name)
    return "done"
