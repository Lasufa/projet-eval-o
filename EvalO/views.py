from .app import app, session
from EvalO.forms import AutoEvalForm, FeedbackForm
from EvalO.model import *
from EvalO.tools import *

from flask import render_template, request

from .forms import *
from datetime import datetime
from dateutil.relativedelta import relativedelta





@app.route("/")


@app.route("/index")
def hello_world():
    return render_template("base.html", title="Hello World", subtitle="")

@app.route("/etudiant/sae/git")
def envoi_git():
    form_lien_git = FormLienGit()
    return render_template("envoi_git.html", form=form_lien_git, title="Envoyer votre git", subtitle="")


@app.route("/etudiant/<int:id_etudiant>/dernieres-notes/")
def dernieres_notes(id_etudiant):
    lesEvaluation = session.query(Evaluation).all()
    evaluations = [e for e in lesEvaluation if str_to_date(str(e.date_creation)) > datetime.now().date() - relativedelta(year=1)]
    non_sae = [e for e in evaluations if e.get_ressource().est_sae == False]
    sae = [e for e in evaluations if e.get_ressource().est_sae == True]
    return render_template("dernieres_notes.html",eval_sae=sae , eval_non_sae=non_sae, id_etudiant=id_etudiant, title="Dernières notes", subtitle="")

@app.route("/etudiant/<int:id_etudiant>/notes-par-ressources/")
def notes_par_ressource(id_etudiant):
    lesRessources = session.query(Ressource).all()
    return render_template("notes_par_ressources.html", ressources=lesRessources, id_etudiant=id_etudiant, title="Notes par ressources", subtitle="")


@app.route("/auto-eval/")
def auto_eval():
    form = AutoEvalForm()
    return render_template("auto_eval.html", title="Auto Evaluation", form=form)

@app.route("/professeur")
def main_professeur():
    return render_template("gerer_evaluations.html", professeur="Cricri", title="Gérer les évaluations", subtitle="")


@app.route("/professeur/noter-evaluation/<int:promo_cible>")
def noter_evaluation_menu(promo_cible):
    lesRessources = session.query(Ressource).all()
    for ress in lesRessources:
        print(ress)
    return render_template("noter_evaluation_menu.html", ressources=lesRessources, title="Noter une évaluation", subtitle="Choisir une evaluation", promo_cible=promo_cible)

@app.route("/feedback/")
def feedback():
    form = FeedbackForm()
    return render_template("feedback.html", title="Noter les elèves", form=form)


@app.route("/professeur/evaluation/creer")
def creer_evaluation():
    return render_template("creer_evaluation.html", professeur="Cricri", title="Gérer les Evaluations", subtitle="Créer une évaluation")

@app.route("/etudiant/<int:id_etudiant>/notes-par-sae/")
def notes_par_sae(id_etudiant):
    les_sae = session.query(Ressource).all()
    etudiant = session.get(Etudiant, id_etudiant)
    return render_template("notes_par_sae.html", saes=les_sae, etudiant=etudiant, id_etudiant=id_etudiant, title="Notes par SAE", subtitle="")
