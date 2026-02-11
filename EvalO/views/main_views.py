from flask_login import login_required, logout_user
from EvalO.model.authentification import enseignant_required

from EvalO.app import app
from EvalO.forms import *

from flask import render_template, request, redirect, url_for, get_flashed_messages, flash

from flask_login import login_user, current_user
from EvalO.model.authentification import etudiant_required

@app.route("/")
@app.route("/index")
def main_page():
    return render_template("index.html")

@app.route("/enseignant/session", methods=["GET", "POST"])
def login_enseignant():
    un_form=LoginEnseignantForm()
    if not un_form.is_submitted():
        un_form.next.data = request.args.get('next')
    elif un_form.validate_on_submit():
        un_enseignant=un_form.get_authenticated_enseignant()
        if un_enseignant:
            login_user(un_enseignant)
            get_flashed_messages()
            redirection =url_for("main_professeur")
            return redirect(redirection)
        else:
            flash("Identifiant et/ou mot de passe incorrect", "danger")
    return render_template("enseignant/login_enseignant.html", title="Connexion enseignant", form=un_form)

@app.route("/professeur", methods=["GET"])
@enseignant_required()
def main_professeur():
    return render_template("enseignant/evaluations/gerer_evaluations.html",est_enseignant=isinstance(current_user, Enseignant), professeur=current_user, title="Gérer les évaluations", subtitle="")

@app.route("/etudiant/session", methods=["GET","POST"])
def login_etudiant():
    un_form=LoginEtudiantForm()
    if not un_form.is_submitted():
        un_form.next.data = request.args.get('next')
    elif un_form.validate_on_submit():
        un_etudiant=un_form.get_authenticated_etudiant()
        if un_etudiant:
            login_user(un_etudiant)
            get_flashed_messages()
            redirection = url_for("main_etudiant")
            return redirect(redirection)
        else:
            flash("Identifiant et/ou mot de passe incorrect", "danger")
    return render_template("etudiant/login_etudiant.html", title="Connexion étudiant", form=un_form)

@app.route("/etudiant", methods=["GET"])
@etudiant_required()
def main_etudiant():
    return redirect(url_for('dernieres_notes', id_etudiant=current_user.get_id_etudiant()))

@app.route("/session", methods=["GET"])
@login_required
def logout():
    logout_user()
    return redirect(url_for("main_page"))