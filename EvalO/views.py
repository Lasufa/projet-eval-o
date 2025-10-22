from .app import app

from flask import render_template, request


@app.route("/")
def hello_world():
    return render_template("base.html", title="Hello World")


