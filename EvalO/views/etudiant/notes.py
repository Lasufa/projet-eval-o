from EvalO.app import app, session, db
from EvalO.model import *
from EvalO.forms import *

from flask import render_template, redirect, request, url_for, flash

from flask_login import current_user
from datetime import date, datetime
from dateutil.relativedelta import relativedelta
from EvalO.model.authentification import etudiant_required

@app.route("/etudiant/sae/<int:id_etudiant>/git/<int:num_evaluation>", methods=["POST", "GET"])
@etudiant_required()
def envoi_git(id_etudiant : int, num_evaluation : int) -> str:
    """L'etudiant peut envoyer son lien git pour une sae

    Args:
        id_etudiant (int): L'id de l'etudiant
        num_evaluation (int): L'identifiant de l'evaluation

    Returns:
        render_template: la page d'envoi du lien git une fois le bouton confirmer cliqué
        si l'operation a reussi ou non
    """
    form_lien_git = FormLienGit(num_evaluation)
    etudiant = Etudiant.get_one(id_etudiant)

    appartenances = db.session.query(Appartenir).join(Groupe).filter(
        Appartenir.id_etudiant == id_etudiant, 
        Groupe.num_evaluation == num_evaluation
    ).first()
    
    groupes = [appartenances] if appartenances else []
    
    if form_lien_git.validate_on_submit():
        try:
            if appartenances:
                groupe = appartenances.get_relation_groupe()
                groupe.set_lien_git(form_lien_git.get_lien_git())
                db.session.commit()
                flash("Opération réussie.", "success")
            else:
                flash("Vous n'avez pas de groupe pour cette évaluation.", "warning")
        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de l'insertion du lien git : " + str(e), "danger")
        
        return redirect(url_for("envoi_git", id_etudiant=id_etudiant, num_evaluation=num_evaluation))
    
    return render_template("etudiant/evaluations/envoi_git.html", 
                         form=form_lien_git, 
                         title="Envoyer votre git",
                         subtitle="", 
                         groupes=groupes, 
                         etudiant=etudiant, 
                         id_etudiant=id_etudiant,
                         num_evaluation=num_evaluation, 
                         est_etudiant=isinstance(current_user, Etudiant))

@app.route("/etudiant/<int:id_etudiant>/notes-par-competences")
@etudiant_required()
def notes_par_competences(id_etudiant : int) -> str:
    """
        Affiche les notes de l'étudiant par compétences.

    Args:
        id_etudiant (int): L'identifiant de l'étudiant.

    Returns:
        str: La page affichant les notes de l'étudiant par compétences, ainsi que des statistiques générales sur la promotion.
    """

    etudiant = Etudiant.get_one_or_404(id_etudiant)
    competences = Competence.all()


    moyenne_generale = etudiant.moyenne_generale()

    promo_etudiants = Etudiant.query.filter_by(annee_but=etudiant.get_annee_but()).all()

    moyennes_promo = [
        etudiant_promo.moyenne_generale() for etudiant_promo in promo_etudiants
        if etudiant_promo.moyenne_generale() is not None
    ]

    if moyennes_promo:
        moyenne_promo_generale = sum(moyennes_promo) / len(moyennes_promo)
        max_promo = max(moyennes_promo)
        min_promo = min(moyennes_promo)
    else:
        moyenne_promo_generale = max_promo = min_promo = None

    data = []
    for competence in competences:
        moyenne_competence = etudiant.moyenne_competence(competence)
        rang = etudiant.rang_competence(competence)

        ressources_data = []
        for ressource in competence.get_ressources():
            note = etudiant.moyenne_ressource(ressource)
            coeff = ressource.get_coef_ressource(competence.get_num_competence())
            ressources_data.append({"nom_ressource": ressource.get_nom_ressource(), "note": note, "coeff": coeff})

        data.append({"competence": competence.get_nom_competence(), "moyenne": moyenne_competence, "rang": rang, "ressources": ressources_data})

    return render_template("etudiant/notes/notes_par_competences.html", etudiant=etudiant, competences=data, moyenne_generale=moyenne_generale,
                           moyenne_promo=moyenne_promo_generale, max_promo=max_promo, min_promo=min_promo, est_etudiant=isinstance(current_user, Etudiant), title="Notes par compétences",
                           subtitle="", id_etudiant=etudiant.get_id_etudiant())

@app.route("/etudiant/<int:id_etudiant>/dernieres-notes")
@etudiant_required()
def dernieres_notes(id_etudiant : int) -> str:
    """
        Affiche les dernières notes de l'étudiant pour les évaluations.

    Args:
        id_etudiant (int): L'identifiant de l'étudiant.

    Returns:
        str: La page affichant les dernières notes de l'étudiant.
    """
    evaluations = Evaluation.all()
    etudiant = session.query(Etudiant).filter_by(id_etudiant=id_etudiant).first()
    list_evals_bonne_annee = []
    for evaluation in evaluations:
        ressource = evaluation.get_ressource()
        if ressource.get_promo_cible() == etudiant.get_annee_but():
            list_evals_bonne_annee.append(evaluation)
    date_min_evaluations = date.today() - relativedelta(years=1)
    evaluations = [evaluation for evaluation in list_evals_bonne_annee if evaluation.get_date() > date_min_evaluations]
    non_sae = [evaluation_non_sae for evaluation_non_sae in evaluations if evaluation_non_sae.get_ressource() and evaluation_non_sae.get_ressource().ressource_est_sae() == False]
    sae = [evaluation_sae for evaluation_sae in evaluations if evaluation_sae.get_ressource() and evaluation_sae.get_ressource().ressource_est_sae() == True]
    return render_template("etudiant/notes/dernieres_notes.html", evaluations_sae=sae, evaluations_non_sae=non_sae, id_etudiant=id_etudiant, est_etudiant=isinstance(current_user, Etudiant), title="Dernières notes", subtitle="")

@app.route("/etudiant/<int:id_etudiant>/evaluations/<int:num_evaluation>/statistiques")
@etudiant_required()
def pop_up_statistiques(id_etudiant : int, num_evaluation : int):
    evaluations = Evaluation.all()
    etudiant = Etudiant.get_one(id_etudiant)
    list_evals_bonne_annee = []
    for evaluation in evaluations:
        ressource = evaluation.get_ressource()
        if ressource.get_promo_cible() == etudiant.get_annee_but():
            list_evals_bonne_annee.append(evaluation)
    evaluations = [evaluation for evaluation in list_evals_bonne_annee if
                   evaluation.get_date() > datetime.now().date() - relativedelta(year=1)]
    non_sae = [evaluation_non_sae for evaluation_non_sae in evaluations if evaluation_non_sae.get_ressource() and evaluation_non_sae.get_ressource().ressource_est_sae() == False]
    sae = [evaluation_sae for evaluation_sae in evaluations if evaluation_sae.get_ressource() and evaluation_sae.get_ressource().ressource_est_sae() == True]

    note_eleve=Recevoir.get_one(id_etudiant, num_evaluation).get_note_finale()
    obtenir_total = ObtenirTotal.get_one(id_etudiant, num_evaluation)
    note_auto_evaluation=obtenir_total.get_note_auto_eval() if obtenir_total else None
    evaluation=Evaluation.get_one(num_evaluation)
    moyenne_evaluation=evaluation.moyenne_evaluation()
    note_min=evaluation.min_promo()
    note_max=evaluation.max_promo()
    etudiant=Etudiant.get_one(id_etudiant)
    evolutions_competences=etudiant.evolution_moyenne_competence(evaluation)
    next_url = request.args.get("next")
    return render_template("etudiant/notes/popup/pop_up_statistiques.html",
                           id_etudiant=id_etudiant,
                           evaluation=evaluation,
                           note_eleve=note_eleve,
                           auto_evaluation=note_auto_evaluation,
                           note_moyenne=moyenne_evaluation,
                           note_maximum=note_max,
                           note_minimum=note_min,
                           eval_non_sae=non_sae,
                           eval_sae=sae,
                           evolutions_competences=evolutions_competences,
                           next_url=next_url,
                           est_etudiant=isinstance(current_user, Etudiant),
                           title="Statistiques", subtitle="")

@app.route("/etudiant/<int:id_etudiant>/evaluations/<int:num_evaluation>/git")
@etudiant_required()
def pop_up_afficher_git(id_etudiant : int, num_evaluation : int) -> str:
    evaluation = Evaluation.get_one(num_evaluation)
    lien_git = evaluation.get_lien_git_etudiant(id_etudiant)
    next_url = request.args.get("next")
    return render_template("etudiant/notes/popup/pop_up_afficher_git.html",
                           id_etudiant=id_etudiant,
                           evaluation=evaluation,
                           lien_git=lien_git,
                           next_url=next_url,
                           est_etudiant=isinstance(current_user, Etudiant),
                           title="Lien Git", subtitle="")

@app.route("/etudiant/<int:id_etudiant>/notes-par-ressources")
@etudiant_required()
def notes_par_ressource(id_etudiant : int) -> str:
    etudiant = Etudiant.get_one(id_etudiant)
    annee_but = etudiant.get_annee_but()
    les_ressources = session.query(Ressource).filter_by(promo_cible = annee_but).all()
    return render_template("etudiant/notes/notes_par_ressources.html", ressources=les_ressources, id_etudiant=id_etudiant, est_etudiant=isinstance(current_user, Etudiant), title="Notes par ressources", subtitle="")

@app.route("/etudiant/<int:id_etudiant>/notes-par-sae/")
@etudiant_required()
def notes_par_sae(id_etudiant : int) -> str:
    ressources = Ressource.all()
    etudiant = Etudiant.get_one(id_etudiant)
    return render_template("etudiant/notes/notes_par_sae.html", ressources=ressources, etudiant=etudiant, id_etudiant=id_etudiant, est_etudiant=isinstance(current_user, Etudiant), title="Notes par SAE", subtitle="")

@app.route("/etudiant/<int:id_etudiant>/notes-par-sae/<int:num_evaluation>/feedback")
@etudiant_required()
def consulter_feedback(id_etudiant : int, num_evaluation : int) -> str:
    etudiant=Etudiant.get_one(id_etudiant)
    evaluation=Evaluation.get_one(num_evaluation)
    recevoir=Recevoir.get_one(id_etudiant, num_evaluation)
    retour_url = request.args.get("next") or url_for("notes_par_sae", id_etudiant=id_etudiant)
    if recevoir is not None:
        feedback=recevoir.get_feedback()
        return render_template("etudiant/evaluations/consulter_feedback.html", etudiant=etudiant, evaluation=evaluation, feedback=feedback, id_etudiant=etudiant.get_id_etudiant(),est_etudiant=isinstance(current_user, Etudiant), title="Feedback", subtitle="", retour_url=retour_url)
    return redirect(retour_url)

@app.route("/auto-eval/<int:id_etudiant>/<string:vue_associee>/<int:num_evaluation>", methods=["GET"])
@etudiant_required()
def auto_eval(id_etudiant : int, num_evaluation : int, vue_associee : str) -> str:
    form = AutoEvalForm()
    etudiant=Etudiant.get_one(id_etudiant)
    evaluation=Evaluation.get_one(num_evaluation)

    return render_template("etudiant/notes/auto_eval.html",
                           title="Auto Evaluation",
                           est_etudiant=isinstance(current_user, Etudiant),
                           form=form, evaluation=evaluation,
                           etudiant=etudiant,
                           vue_associee=vue_associee)

@app.route("/auto-eval/<int:id_etudiant>/evaluations/<int:num_evaluation>", methods=["POST"])
@etudiant_required()
def inserer_auto_eval(id_etudiant, num_evaluation):
    """

    Args:
        id_etudiant (_type_): _description_
        num_evaluation (_type_): _description_

    Returns:
        _type_: _description_
    """
    form = AutoEvalForm()
    if form.get_note() < 0 or form.get_note() > 20:
        flash("La note doit être comprise entre 0 et 20.", "warning")
        return redirect(url_for("auto_eval", id_etudiant=id_etudiant, num_evaluation=num_evaluation, vue_associee="inserer_auto_eval"))
    if form.validate_on_submit():
        try:
            auto_eval = ObtenirTotal.get_one(id_etudiant, num_evaluation)
            if auto_eval:
                auto_eval.note_auto_eval = form.get_note()
            else:
                auto_eval = ObtenirTotal(id_etudiant=id_etudiant,
                                            num_evaluation=num_evaluation,
                                            note_auto_eval=form.get_note())
                db.session.add(auto_eval)
            db.session.commit()
            flash(f"Votre note pour l'auto-eval est {form.get_note()}/20", "success")
        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de l'envoi de l'auto-évaluation : " + str(e), "danger")
    return redirect(url_for("inserer_auto_eval", id_etudiant=id_etudiant, num_evaluation = num_evaluation))
