from .app import app
from EvalO.forms import Auto_eval_form, Feedback_form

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


@app.route("/auto-eval/")
def auto_eval():
    form = Auto_eval_form()
    return render_template("auto_eval.html", title="Auto Evaluation", form=form)

@app.route("/professeur")
def main_professeur():
    return render_template("gerer_evaluations.html", professeur="Cricri", title="Gérer les évaluations", subtitle="")


@app.route("/feedback/")
def feedback():
    form = Feedback_form()
    return render_template("feedback.html", title="Noter les elèves", form=form)


@app.route("/professeur/evaluation/creer")
def creer_evaluation():
    return render_template("creer_evaluation.html", professeur="Cricri", title="Gérer les Evaluations", subtitle="Créer une évaluation")