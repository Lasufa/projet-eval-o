from .app import app, session
from EvalO.forms import AutoEvalForm, FeedbackForm
from EvalO.model import *

from flask import render_template, request

from .forms import *


@app.route("/")
@app.route("/index/")
def hello_world():
    return render_template("base.html", title="Hello World", subtitle="")

@app.route("/etudiant/sae/git/")
def envoi_git():
    form_lien_git = FormLienGit()
    return render_template("envoi_git.html", form=form_lien_git, title="Envoyer votre git", subtitle="")

@app.route("/etudiant/<int:id_etudiant>/notes-par-competences/")
def notes_par_competences(id_etudiant):
    etudiant = session.get(Etudiant, id_etudiant)
    les_competences = session.query(Competence).all()
    return render_template("notes_par_competences.html", etudiant=etudiant, competences=les_competences, title="Notes par compétences", subtitle="")

@app.route("/auto-eval/")
def auto_eval():
    form = AutoEvalForm()
    return render_template("auto_eval.html", title="Auto Evaluation", form=form)

@app.route("/professeur/")
def main_professeur():
    return render_template("gerer_evaluations.html", professeur="Cricri", title="Gérer les évaluations", subtitle="")


@app.route("/professeur/noter-evaluation/<int:promo_cible>/")
def noter_evaluation_menu(promo_cible):
    les_ressources = session.query(Ressource).all()
    return render_template("noter_evaluation_menu.html", ressources=les_ressources, title="Noter une évaluation", subtitle="Choisir une evaluation", promo_cible=promo_cible)

@app.route("/feedback/")
def feedback():
    form = FeedbackForm()
    return render_template("feedback.html", title="Noter les elèves", form=form)


@app.route("/professeur/evaluation/creer/")
def creer_evaluation():
    return render_template("creer_evaluation.html", professeur="Cricri", title="Gérer les Evaluations", subtitle="Créer une évaluation")