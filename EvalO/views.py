from .app import app

from flask import render_template, request

from .forms import *


@app.route("/")
@app.route("/index")
def hello_world():
    return render_template("base.html", title="Hello World")

@app.route("/etudiant/sae/git")
def envoi_git():
    form_lien_git = FormLienGit()
    return render_template("envoi_git.html", form=form_lien_git, title="Envoyer votre git")
