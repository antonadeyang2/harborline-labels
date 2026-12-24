"""Paper roomb for the label service."""
import os

from flask import Flask, request

app = Flask(__name__)


@app.route("/paper_roomb")
def paper_roomb():
    name = request.args.get("name", "")
    os.system("lpoptions -p " + name)
    return "done"
