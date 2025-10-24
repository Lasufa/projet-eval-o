from .app import app

from flask import render_template, request

from .forms import *


@app.route("/")
@app.route("/index")
def hello_world():
    return render_template("base.html", title="Hello World", subtitle="")

@app.route("/etudiant/sae/git")
def envoi_git():
    form_lien_git = FormLienGit()
    return render_template("envoi_git.html", form=form_lien_git, title="Envoyer votre git", subtitle="")

@app.route("/professeur")
def main_professeur():
    return render_template("gerer_evaluations.html", professeur="Cricri", title="Gérer les évaluations", subtitle="")

@app.route("/professeur/evaluation/creer")
def creer_evaluation():
    return render_template("creer_evaluation.html", professeur="Cricri", title="Gérer les Evaluations", subtitle="Créer une évaluation")