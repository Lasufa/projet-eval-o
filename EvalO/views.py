from .app import app, session, db
from EvalO.forms import AutoEvalForm, FeedbackForm, FormLienGit, CreerEvaluationForm
from EvalO.model import *
from EvalO.tools import *

from flask import render_template, request, redirect, url_for, flash

from .forms import *
from datetime import datetime
from dateutil.relativedelta import relativedelta

@app.route("/")
def main_page():
    """Redige vers la page du professeur

    Returns:
        redirect: redirection vers la page du professeur
    """
    return redirect(url_for("dernieres_notes", id_etudiant=1))

@app.route("/index/")
def hello_world():
    return render_template("base.html", title="Hello World", subtitle="")

@app.route("/etudiant/sae/<int:id_etudiant>/git/<int:id_evaluation>/", methods=("POST", "GET"))
def envoi_git(id_etudiant, id_evaluation):
    """L'etudiant peut envoyer son lien git pour une sae

    Args:
        id_etudiant (int): L'id de l'etudiant

    Returns:
        render_template: la page d'envoi du lien git une fois le bouton confirmer cliqué
        si l'operation a reussi ou non
    """
    form_lien_git = FormLienGit(id_evaluation)
    etudiant = db.session.query(Etudiant).get(id_etudiant)  
    groupes = etudiant.relation_appartenir
    appartenances = (db.session.query(Appartenir).join(Groupe).filter(Appartenir.id_etudiant == id_etudiant,Groupe.num_evaluation == id_evaluation).first())
    if form_lien_git.validate_on_submit():
        try:
            if appartenances:
                groupe = appartenances.relation_groupe
                groupe.lien_git = form_lien_git.lien_git.data
                db.session.commit()
                flash("Opération réussie.", "success")
            else: 
                flash("Vous n'avez pas de groupe pour cette évaluation.", "warning")
        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de l'insertion du lien git : " + str(e), "danger")

        return redirect(url_for("envoi_git",id_etudiant=id_etudiant,id_evaluation=id_evaluation))
    
    return render_template("envoi_git.html", form=form_lien_git, title="Envoyer votre git", subtitle="", groupes=groupes, etudiant=etudiant, id_etudiant=id_etudiant, id_evaluation=id_evaluation)

@app.route("/etudiant/<int:id_etudiant>/rejoindre-un-groupe/<int:id_evaluation>/", methods=("POST", "GET"))
def rejoindre_groupe(id_etudiant, id_evaluation):
    form_rejoindre_un_groupe = RejoindreUnGroupeForm(id_evaluation)
    etudiant = session.get(Etudiant, id_etudiant)
    groupe = None
    if form_rejoindre_un_groupe.validate_on_submit():
        id_groupe = form_rejoindre_un_groupe.nom_groupe.data
        groupe = db.session.get(Groupe, id_groupe)
        
        if groupe.num_evaluation != id_evaluation:
            flash("Ce groupe n'appartient pas à cette évaluation.", "danger")
            return redirect(url_for("rejoindre_groupe", id_etudiant=id_etudiant, id_evaluation=id_evaluation))

        ancien_lien = (
            db.session.query(Appartenir)
            .join(Groupe)
            .filter(Appartenir.id_etudiant == id_etudiant)
            .filter(Groupe.num_evaluation == id_evaluation)
            .first()
        )

        if ancien_lien:
            db.session.delete(ancien_lien)
            db.session.commit()
            flash("Vous avez quitté votre ancien groupe pour cette évaluation.", "info")

        deja_membre = db.session.query(Appartenir).filter_by(
        id_etudiant=id_etudiant,
        id_groupe=groupe.id_groupe
        ).first()

        if deja_membre:
            flash("Vous faites déjà partie de ce groupe.", "info")
            return redirect(url_for("rejoindre_groupe", id_etudiant=id_etudiant, id_evaluation=id_evaluation))
        
        if groupe.nb_etu_max_groupe <= db.session.query(Appartenir).filter_by(id_groupe=groupe.id_groupe).count():
            flash("Le groupe est plein.", "warning")
        
        else:
            try:
                lien = Appartenir(id_etudiant=id_etudiant, id_groupe=groupe.id_groupe)
                db.session.add(lien)
                db.session.commit()
                flash("Vous avez rejoint le groupe avec succès !", "success")
            except Exception as e:
                db.session.rollback()
                flash("Erreur lors de l'insertion du groupe : " + str(e), "danger")
    return render_template("rejoindre_un_groupe.html", etudiant=etudiant, form=form_rejoindre_un_groupe,id_etudiant=id_etudiant,id_evaluation=id_evaluation, title="Rejoindre un groupe", subtitle="")

@app.route("/etudiant/<int:id_etudiant>/cree-groupe/<int:id_evaluation>/", methods=("POST","GET"))
def creer_groupe(id_etudiant, id_evaluation):
    etudiant = session.get(Etudiant, id_etudiant)
    groupe = Groupe(etudiant.prenom_etudiant, 4, id_evaluation)
    appartenance_existante = (db.session.query(Appartenir).join(Groupe).filter(Appartenir.id_etudiant == id_etudiant,Groupe.num_evaluation == id_evaluation).first())
    if appartenance_existante:
        flash("Vous appartenez déjà à un groupe pour cette évaluation.","warning")
        return redirect(url_for("rejoindre_groupe",id_etudiant=id_etudiant,id_evaluation=id_evaluation))
    try:
        db.session.add(groupe)
        db.session.commit()
        appartenir = Appartenir(id_etudiant=id_etudiant, id_groupe=groupe.id_groupe)
        all_appartenir_etudiant = session.query(Appartenir).filter_by(id_groupe=groupe.id_groupe).all()
        for appartenir in all_appartenir_etudiant:
            if appartenir.id_etudiant == id_etudiant and appartenir.id_groupe != groupe.id_groupe and appartenir.get_groupe(appartenir.id_groupe).num_evaluation == id_evaluation:
                db.session.delete(appartenir)
                db.session.commit()
        db.session.add(appartenir)
        db.session.commit()
        flash("Opération réussie, vous avez créé le groupe : " + groupe.nom_groupe +".", "success")
    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de la création du groupe : " + str(e), "danger")
    return redirect(url_for('rejoindre_groupe', id_etudiant=id_etudiant, id_evaluation=id_evaluation))

@app.route("/etudiant/<int:id_etudiant>/eraser-groupe/<int:id_evaluation>/", methods=["POST"])
def eraser_groupe(id_etudiant, id_evaluation):
    lien = (
        db.session.query(Appartenir)
        .join(Groupe)
        .filter(Appartenir.id_etudiant == id_etudiant)
        .filter(Groupe.num_evaluation == id_evaluation)
        .first()
    )

    if lien is None:
        flash("Vous n'appartenez à aucun groupe pour cette évaluation.", "warning")
        return redirect(url_for("rejoindre_groupe", id_etudiant=id_etudiant, id_evaluation=id_evaluation))

    groupe = lien.relation_groupe
    db.session.delete(lien)
    db.session.flush()
    db.session.commit()
    nb_membres = db.session.query(Appartenir).filter_by(id_groupe=groupe.id_groupe).count()
    if nb_membres == 0:
        db.session.delete(groupe)
        db.session.commit()

    return redirect(url_for("rejoindre_groupe", id_etudiant=id_etudiant, id_evaluation=id_evaluation))

@app.route("/etudiant/<int:id_etudiant>/notes-par-competences/")
def notes_par_competences(id_etudiant):
    etudiant = Etudiant.query.get_or_404(id_etudiant)
    competences = Competence.query.all()

    moyenne_generale = etudiant.moyenne_generale()

    promo_etudiants = Etudiant.query.filter_by(annee_but=etudiant.annee_but).all()

    moyennes_promo = [
        e.moyenne_generale() for e in promo_etudiants
        if e.moyenne_generale() is not None
    ]

    if moyennes_promo:
        moyenne_promo_generale = sum(moyennes_promo) / len(moyennes_promo)
        max_promo = max(moyennes_promo)
        min_promo = min(moyennes_promo)
    else:
        moyenne_promo_generale = max_promo = min_promo = None

    data = []
    for competence in competences:
        moyenne_c = etudiant.moyenne_competence(competence)
        rang = etudiant.rang_competence(competence)

        ressources_data = []
        for ressource in competence.get_ressources():
            note = etudiant.moyenne_ressource(ressource)
            coeff = ressource.get_coef_ressource(competence.num_competence)
            ressources_data.append({"nom_ressource": ressource.nom_ressource, "note": note, "coeff": coeff})

        data.append({"competence": competence.nom_competence, "moyenne": moyenne_c, "rang": rang, "ressources": ressources_data})

    return render_template("notes_par_competences.html", etudiant=etudiant, competences=data, moyenne_generale=moyenne_generale,
                           moyenne_promo=moyenne_promo_generale, max_promo=max_promo, min_promo=min_promo, title="Notes par compétences",
                           subtitle="", id_etudiant=etudiant.id_etudiant)

@app.route("/etudiant/<int:id_etudiant>/dernieres-notes/")
def dernieres_notes(id_etudiant):

    les_evaluations = session.query(Evaluation).filter_by().all()
    etudiant = session.query(Etudiant).filter_by(id_etudiant=id_etudiant).first()
    list_evals_bonne_annee = []
    for e in les_evaluations:
        ressource = e.get_ressource()
        if ressource.promo_cible == etudiant.annee_but:
            list_evals_bonne_annee.append(e)
    evaluations = [e for e in list_evals_bonne_annee if str_to_date(str(e.date_creation)) > datetime.now().date() - relativedelta(year=1)]
    non_sae = [e for e in evaluations if e.get_ressource() and e.get_ressource().est_sae == False]
    sae = [e for e in evaluations if e.get_ressource() and e.get_ressource().est_sae == True]
    return render_template("dernieres_notes.html", eval_sae=sae , eval_non_sae=non_sae, id_etudiant=id_etudiant, title="Dernières notes", subtitle="")

@app.route("/etudiant/<int:id_etudiant>/evaluations/<int:id_evaluation>/statistiques")
def pop_up_statistiques(id_etudiant, id_evaluation):
    les_evaluations = session.query(Evaluation).filter_by().all()
    etudiant = session.query(Etudiant).filter_by(id_etudiant=id_etudiant).first()
    list_evals_bonne_annee = []
    for e in les_evaluations:
        ressource = e.get_ressource()
        if ressource.promo_cible == etudiant.annee_but:
            list_evals_bonne_annee.append(e)
    evaluations = [e for e in list_evals_bonne_annee if
                   str_to_date(str(e.date_creation)) > datetime.now().date() - relativedelta(year=1)]
    non_sae = [e for e in evaluations if e.get_ressource() and e.get_ressource().est_sae == False]
    sae = [e for e in evaluations if e.get_ressource() and e.get_ressource().est_sae == True]

    note_eleve=Recevoir.get_one(id_etudiant, id_evaluation).get_note_finale()
    note_auto_eval=ObtenirTotal.get_one(id_etudiant, id_evaluation).get_note_auto_eval()
    evaluation=Evaluation.get_one(id_evaluation)
    moyenne_eval=evaluation.moyenne_evaluation()
    note_min=evaluation.min_promo()
    note_max=evaluation.max_promo()
    etudiant=Etudiant.get_one(id_etudiant)
    evolutions_competences=etudiant.evolution_moyenne_competence(evaluation)
    return render_template("pop_up_statistiques.html",
                           id_etudiant=id_etudiant,
                           evaluation=evaluation,
                           note_eleve=note_eleve,
                           auto_evaluation=note_auto_eval,
                           note_moyenne=moyenne_eval,
                           note_maximum=note_max,
                           note_minimum=note_min,
                           eval_non_sae=non_sae,
                           eval_sae=sae,
                           evolutions_competences=evolutions_competences)

@app.route("/etudiant/<int:id_etudiant>/notes-par-ressources/")
def notes_par_ressource(id_etudiant):
    etudiant = session.query(Etudiant).filter_by(id_etudiant=id_etudiant).first()
    annee_but = etudiant.annee_but
    les_ressources = session.query(Ressource).filter_by(promo_cible = annee_but).all()
    return render_template("notes_par_ressources.html", ressources=les_ressources, id_etudiant=id_etudiant, title="Notes par ressources", subtitle="")


@app.route("/professeur/update-evaluation/<int:id_evaluation>/promo/<int:promo_cible>/")
def update_evaluation(promo_cible, id_evaluation):
    eval = session.query(Evaluation).filter_by(num_evaluation=id_evaluation).first()
    form = CreerEvaluationForm(promo_cible, nom_evaluation=eval.nom_evaluation,
                               coef_evaluation=eval.coef_evaluation,
                               combo_box_ressource=eval.get_ressource().nom_ressource)
    return render_template("update_eval_simple.html", title="Gérer les évaluations", subtitle="Créer une évaluation simple", form=form, promo_cible=promo_cible, id_evaluation=id_evaluation)


@app.route("/update-evaluation/<int:id_evaluation>/promo/<int:promo_cible>/", methods=("POST",))
def save_eval_simple(id_evaluation, promo_cible):
    eval = session.query(Evaluation).filter_by(num_evaluation=id_evaluation).first()
    form = CreerEvaluationForm(promo_cible)
    if form.validate_on_submit():
        try:
            eval.nom_evaluation = form.nom_evaluation.data
            eval.coef_evaluation = form.coef_evaluation.data
            eval.id_ressource = form.combo_box_ressource.data
            db.session.commit()
            flash("Opération réussie.", "success")
        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de la mise à jour de l'évaluation : " + str(e), "danger")
        return redirect(url_for('rechercher_evaluation', promo_cible=promo_cible))
    return render_template("update_eval_simple.html", title="Gérer les évaluations", subtitle="Mettre à jour une évaluation simple", form=form, promo_cible=promo_cible, id_evaluation=id_evaluation)


@app.route("/delete-evaluation/<int:id_evaluation>/promo/<int:promo_cible>/")
def delete_evaluation(id_evaluation, promo_cible):
    les_ressources = session.query(Ressource).all()
    eval = session.query(Evaluation).filter_by(num_evaluation=id_evaluation).first()
    return render_template("pop_up_supprimer_eval_simple.html", title="Gérer les évaluations",ressources=les_ressources,  subtitle="Rechercher une évaluation", promo_cible=promo_cible, eval=eval)
    

@app.route("/erase-evaluation/<int:id_evaluation>/promo/<int:promo_cible>/", methods=("POST","GET"))
def erase_evaluation(id_evaluation, promo_cible):
    eval = session.query(Evaluation).filter_by(num_evaluation=id_evaluation).first()
    try:
        db.session.query(ObtenirTotal).filter_by(id_evaluation=id_evaluation).delete()
        db.session.query(Remplir).filter_by(num_evaluation=id_evaluation).delete()
        db.session.query(Recevoir).filter_by(num_evaluation=id_evaluation).delete()
        db.session.query(Critere).filter_by(num_evaluation=id_evaluation).delete()
        db.session.query(Bonus).filter_by(num_evaluation=id_evaluation).delete()
        db.session.query(Livrable).filter_by(num_evaluation=id_evaluation).delete()
        db.session.commit()

        db.session.delete(eval) 
        db.session.commit()
        flash("Évaluation supprimée avec succès.", "success")
    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de la suppression de l'évaluation : " + str(e), "danger")
    return redirect(url_for('rechercher_evaluation', promo_cible=promo_cible))


@app.route("/professeur/creer-evaluation/<int:promo_cible>/")
def creer_evaluation_menu(promo_cible):
    form = CreerEvaluationForm(promo_cible)
    return render_template("creer_eval_simple.html", title="Gérer les évaluations", subtitle="Créer une évaluation simple", form=form, promo_cible=promo_cible)

@app.route('/creer-evaluation/<int:promo_cible>', methods =("POST" ,))
def insert_eval_simple(promo_cible):
    un_form = CreerEvaluationForm(promo_cible)
    if un_form.validate_on_submit():
        try :
            inserted_evaluation = Evaluation(nom_evaluation=un_form.nom_evaluation.data,
                                   coef_evaluation=un_form.coef_evaluation.data,
                                   id_ressource=un_form.combo_box_ressource.data,
                                   description_evaluation="",
                                   date_creation=str(datetime.now().date()),
                                   git_demande=False)
            db.session.add(inserted_evaluation)
            db.session.commit()
            flash("Opération réussie.", "success")

        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de l'insertion de l'évaluation : " + str(e), "danger")

        return redirect(url_for('main_professeur'))
    return render_template("creer_eval_simple.html", title="Gérer les évaluations", subtitle="Créer une évaluation simple", form=un_form, promo_cible=promo_cible)

@app.route("/professeur/creer-sae/<int:promo_cible>/")
def creer_sae_menu(promo_cible):
    form_creer_sae = CreerSaeForm(promo_cible)
    form_rechercher_acs = RechercherACSForm()
    form_creer_acs = CreerACSForm()
    form_ajouter_critere = AjouterCritereForm()
    form_ajouter_livrable = AjouterLivrableForm()
    form_ajouter_bonus = AjouterBonusForm()
    form_ajouter_description = AjouterDescriptionSAEForm()
    return render_template("creer_sae.html", title="Gérer les évaluations", subtitle="Créer une SAE", form_creer_sae=form_creer_sae,
                           form_rechercher_acs=form_rechercher_acs, form_creer_acs=form_creer_acs, form_ajouter_critere=form_ajouter_critere,
                           form_ajouter_livrable=form_ajouter_livrable, form_ajouter_bonus=form_ajouter_bonus, form_ajouter_description=form_ajouter_description,
                           promo_cible=promo_cible)

@app.route("/professeur/noter-etudiant/<int:id_evaluation>/")
def noter_etudiant(id_evaluation):
    evaluation = session.query(Evaluation).filter_by(num_evaluation=id_evaluation).first()
    all_recevoir = session.query(Recevoir).filter_by(num_evaluation=id_evaluation).all()
    etudiant_a_retirer =  {etudiant_note.get_etudiant(etudiant_note.id_etudiant) for etudiant_note in all_recevoir}
    form_noter_etudiant = NoterEtudiantForm(promo_cible=evaluation.get_ressource().promo_cible, etudiants_a_retirer=etudiant_a_retirer)
    return render_template("noter_etudiants.html", form=form_noter_etudiant, etudiants_note=all_recevoir, evaluation=evaluation, title="Noter les étudiants", subtitle="")

@app.route("/noter-etudiant/ajouter/<int:id_evaluation>/", methods=("POST",))
def insert_note(id_evaluation):
    evaluation = session.query(Evaluation).filter_by(num_evaluation=id_evaluation).first()
    etudiants_note = session.query(Recevoir).filter_by(num_evaluation=id_evaluation).all()
    etudiant_a_retirer =  {etudiant_note.get_etudiant(etudiant_note.id_etudiant) for etudiant_note in etudiants_note}
    form_noter_etudiant = NoterEtudiantForm(promo_cible=evaluation.get_ressource().promo_cible, etudiants_a_retirer=etudiant_a_retirer)
    if form_noter_etudiant.validate_on_submit():
        if form_noter_etudiant.note.data < 0 or form_noter_etudiant.note.data > 20:
            flash("La note doit être comprise entre 0 et 20.", "warning")
        else:
            try:
                nouvelle_note = Recevoir(id_etudiant=form_noter_etudiant.combo_box_etudiant.data,
                                        num_evaluation=id_evaluation,
                                        note_finale=form_noter_etudiant.note.data)
                db.session.add(nouvelle_note)
                db.session.commit()
            except Exception as e:
                db.session.rollback()
                flash("Erreur lors de l'insertion de la note : " + str(e), "danger")
    return redirect(url_for('noter_etudiant', id_evaluation=id_evaluation))

@app.route("/noter-etudiant/supprimer/<int:id_evaluation>/etudiant/<int:id_etudiant>/", methods=("POST","GET"))
def erase_note(id_evaluation, id_etudiant):
    try:
        db.session.query(Recevoir).filter_by(num_evaluation=id_evaluation, id_etudiant=id_etudiant).delete()
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de la suppression de la note : " + str(e), "danger")
    return redirect(url_for('noter_etudiant', id_evaluation=id_evaluation))


@app.route("/feedback/<int:id_evaluation>/etudiant/<int:id_etudiant>/")
def feedback(id_evaluation, id_etudiant):
    evaluation = session.query(Evaluation).filter_by(num_evaluation=id_evaluation).first()
    etudiant = session.query(Etudiant).filter_by(id_etudiant=id_etudiant).first()
    recevoir = session.query(Recevoir).filter_by(num_evaluation=id_evaluation, id_etudiant=id_etudiant).first()
    if recevoir.feedback is not None:
        form_feedback = FeedbackForm(feedback=recevoir.feedback)
    else:
        form_feedback = FeedbackForm()
    return render_template("feedback.html", form=form_feedback, evaluation=evaluation, etudiant=etudiant, title="Donner un feedback", subtitle="")

@app.route("/feedback/submit/<int:id_evaluation>/etudiant/<int:id_etudiant>/", methods=("POST",))
def submit_feedback(id_evaluation, id_etudiant):
    form_feedback = FeedbackForm()
    if form_feedback.validate_on_submit():
        try:
            recevoir = session.query(Recevoir).filter_by(num_evaluation=id_evaluation, id_etudiant=id_etudiant).first()
            recevoir.feedback = form_feedback.feedback.data
            db.session.commit()
            flash("Feedback enregistré avec succès.", "success")
        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de l'enregistrement du feedback : " + str(e), "danger")
    return redirect(url_for('noter_etudiant', id_evaluation=id_evaluation))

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


@app.route("/professeur/rechercher-evaluation/<int:promo_cible>/")
def rechercher_evaluation(promo_cible):
    les_ressources = session.query(Ressource).all()
    return render_template("rechercher_evaluation_menu.html", ressources=les_ressources, title="gérer les évaluations", subtitle="rechercher une evaluation", promo_cible=promo_cible)

@app.route("/professeur/evaluation/creer/")
def creer_evaluation():
    return render_template("creer_evaluation.html", professeur="Cricri", title="Gérer les Evaluations", subtitle="Créer une évaluation")

@app.route("/etudiant/<int:id_etudiant>/notes-par-sae/")
def notes_par_sae(id_etudiant):
    les_sae = session.query(Ressource).all()
    etudiant = session.get(Etudiant, id_etudiant)
    return render_template("notes_par_sae.html", saes=les_sae, etudiant=etudiant, id_etudiant=id_etudiant, title="Notes par SAE", subtitle="")
