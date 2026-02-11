from EvalO.app import app, db
from EvalO.model import *
from EvalO.forms import *

from flask import render_template, redirect, url_for, flash

from EvalO.model.authentification import etudiant_required

@app.route("/etudiant/<int:id_etudiant>/evaluations/<int:num_evaluation>/bareme/<string:vue_associee>", methods=["GET"])
@etudiant_required()
def bareme_evaluation(id_etudiant, num_evaluation, vue_associee):

    evaluation = Evaluation.get_one(num_evaluation)
    if not evaluation:
        flash("Évaluation introuvable", "error")
        return redirect(url_for("index"))

    etudiant = Etudiant.get_one(id_etudiant)
    if not etudiant:
        flash("Étudiant introuvable", "error")
        return redirect(url_for("index"))

    appartenir = (
        db.session.query(Appartenir)
        .join(Groupe)
        .filter(
            Appartenir.id_etudiant == id_etudiant,
            Groupe.num_evaluation == num_evaluation
        )
        .first()
    )

    groupe = appartenir.get_relation_groupe() if appartenir else None

    membres_groupe = []
    if groupe:
        for appartenir in groupe.get_relation_appartenir():
            membres_groupe.append(appartenir.get_relation_etudiant())
    else:
        membres_groupe = [etudiant]

    form = BaremeForm(evaluation)

    return render_template("etudiant/evaluations/bareme_evaluation.html",form=form, evaluation=evaluation,
                           etudiant=etudiant,groupe=groupe, membres_groupe=membres_groupe,
                           id_etudiant=id_etudiant, title="Barème ", subtitle=evaluation.get_nom_evaluation(),
                           vue_associee=vue_associee, ObtenirCritere=ObtenirCritere, ObtenirCritereGroupe=ObtenirCritereGroupe,
                           ObtenirLivrable=ObtenirLivrable, ObtenirLivrableGroupe=ObtenirLivrableGroupe,
                           ObtenirBonus=ObtenirBonus, ObtenirBonusGroupe=ObtenirBonusGroupe)

@app.route("/etudiant/<int:id_etudiant>/evaluations/<int:num_evaluation>/bareme/<string:vue_associee>/resume", methods=["GET"])
def bareme_apercu(num_evaluation, id_etudiant, vue_associee):
    evaluation = Evaluation.get_one(num_evaluation)
    if not evaluation:
        flash("Évaluation introuvable", "error")
        return redirect(url_for("index"))

    etudiant = Etudiant.get_one(id_etudiant)
    if not etudiant:
        flash("Étudiant introuvable", "error")
        return redirect(url_for("index"))

    appartenir = (
        db.session.query(Appartenir)
        .join(Groupe)
        .filter(
            Appartenir.id_etudiant == id_etudiant,
            Groupe.num_evaluation == num_evaluation
        )
        .first()
    )

    groupe = appartenir.get_relation_groupe() if appartenir else None

    membres_groupe = []
    if groupe:
        for appartenir in groupe.get_relation_appartenir():
            membres_groupe.append(appartenir.get_relation_etudiant())

    form = BaremeForm(evaluation)

    return render_template("etudiant/evaluations/bareme_apercu.html",form=form, evaluation=evaluation,
                           etudiant=etudiant,groupe=groupe, membres_groupe=membres_groupe,
                           id_etudiant=id_etudiant, title="Barème ", subtitle=evaluation.get_nom_evaluation(),
                           vue_associee=vue_associee)