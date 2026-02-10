from .app import app, session, db, cache
from EvalO.model import *

from flask import render_template, request, redirect, url_for, flash, session as flask_session, get_flashed_messages, jsonify
    
from flask_login import login_required, login_user ,logout_user, current_user
from sqlalchemy.orm import joinedload
from .forms import *
from datetime import datetime, date
from dateutil.relativedelta import relativedelta
from EvalO.model.authentification import enseignant_required ,etudiant_required 

@app.route("/")
def main_page():
    return render_template("index.html")

@app.route("/index/")
def hello_world():
    return render_template("base.html", title="Hello World", subtitle="")

@app.route("/login-enseignant/", methods=["GET", "POST"])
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

    return render_template("login_enseignant.html", title="Connexion enseignant", form=un_form)

@app.route("/login-etudiant/", methods=("GET","POST" ,))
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

    return render_template("login_etudiant.html", title="Connexion étudiant", form=un_form)

@app.route("/logout/")
@login_required
def logout():
    logout_user()
    return redirect(url_for("main_page"))

@app.route("/etudiant/")
@etudiant_required()
def main_etudiant():
    return render_template("base_etudiant.html", id_etudiant=current_user.get_id_etudiant(), est_etudiant=isinstance(current_user, Etudiant))

@app.route("/etudiant/sae/<int:id_etudiant>/git/<int:num_evaluation>/", methods=("POST", "GET"))
@etudiant_required()
def envoi_git(id_etudiant, num_evaluation):
    """L'etudiant peut envoyer son lien git pour une sae

    Args:
        id_etudiant (int): L'id de l'etudiant
        num_evaluation (int): L'id de l'evaluation

    Returns:
        render_template: la page d'envoi du lien git une fois le bouton confirmer cliqué
        si l'operation a reussi ou non
    """
    form_lien_git = FormLienGit(num_evaluation)
    etudiant = Etudiant.get_one(id_etudiant)
    groupes = etudiant.get_relation_appartenir()
    appartenances = (db.session.query(Appartenir).join(Groupe).filter(Appartenir.id_etudiant == id_etudiant,Groupe.num_evaluation == num_evaluation).first())
    if form_lien_git.validate_on_submit():
        try:
            if appartenances:
                groupe = appartenances.get_relation_groupe()
                groupe.set_lien_git(form_lien_git.lien_git.data)
                db.session.commit()
                flash("Opération réussie.", "success")
            else: 
                flash("Vous n'avez pas de groupe pour cette évaluation.", "warning")
        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de l'insertion du lien git : " + str(e), "danger")

        return redirect(url_for("envoi_git",id_etudiant=id_etudiant,num_evaluation=num_evaluation))
    
    return render_template("envoi_git.html", form=form_lien_git, title="Envoyer votre git", subtitle="", groupes=groupes, etudiant=etudiant, id_etudiant=id_etudiant, num_evaluation=num_evaluation, est_etudiant=isinstance(current_user, Etudiant))

@app.route("/etudiant/<int:id_etudiant>/rejoindre-un-groupe/<int:num_evaluation>/", methods=("POST", "GET"))
@etudiant_required
def rejoindre_groupe(id_etudiant, num_evaluation):
    form_rejoindre_un_groupe = RejoindreUnGroupeForm(num_evaluation)
    etudiant = Etudiant.get_one(id_etudiant)
    if form_rejoindre_un_groupe.validate_on_submit():
        id_groupe = form_rejoindre_un_groupe.nom_groupe.data
        groupe = Groupe.get_one(id_groupe)

        if groupe.get_num_evaluation() != num_evaluation:
            flash("Ce groupe n'appartient pas à cette évaluation.", "danger")
            return redirect(url_for("rejoindre_groupe", id_etudiant=id_etudiant, num_evaluation=num_evaluation))

        ancien_lien = (
            db.session.query(Appartenir)
            .join(Groupe)
            .filter(Appartenir.id_etudiant == id_etudiant)
            .filter(Groupe.num_evaluation == num_evaluation)
            .first()
        )

        if ancien_lien:
            ancien_groupe = ancien_lien.get_relation_groupe()
            ancien_lien.delete()
            db.session.flush()
            if (ancien_groupe and db.session.query(Appartenir).filter_by(id_groupe=ancien_groupe.id_groupe).count() == 0):
                ancien_groupe.delete()
            db.session.commit()
            flash("Vous avez quitté votre ancien groupe pour cette évaluation.", "info")

        deja_membre = db.session.query(Appartenir).filter_by(
        id_etudiant=id_etudiant,
        id_groupe=groupe.get_id_groupe()
        ).first()

        if deja_membre:
            flash("Vous faites déjà partie de ce groupe.", "info")
            return redirect(url_for("rejoindre_groupe", id_etudiant=id_etudiant, num_evaluation=num_evaluation))
        
        if groupe.get_nb_etu_max_groupe() <= db.session.query(Appartenir).filter_by(id_groupe=groupe.get_id_groupe()).count():
            flash("Le groupe est plein.", "warning")
        
        else:
            try:
                lien = Appartenir(id_etudiant=id_etudiant, id_groupe=groupe.get_id_groupe())
                lien.add()
                db.session.commit()
                flash("Vous avez rejoint le groupe avec succès !", "success")
            except Exception as e:
                db.session.rollback()
                flash("Erreur lors de l'insertion du groupe : " + str(e), "danger")
        return redirect(url_for("rejoindre_groupe", id_etudiant=id_etudiant, id_evaluation=id_evaluation))
    next_url = request.args.get("next")
    return render_template("rejoindre_un_groupe.html", etudiant=etudiant, form=form_rejoindre_un_groupe,id_etudiant=id_etudiant,id_evaluation=id_evaluation, next_url=next_url, est_etudiant=isinstance(current_user, Etudiant), title="Rejoindre un groupe", subtitle="")

@app.route("/etudiant/<int:id_etudiant>/cree-groupe/<int:num_evaluation>/", methods=("POST","GET"))
@etudiant_required
def creer_groupe(id_etudiant, num_evaluation):
    etudiant = Etudiant.get_one(id_etudiant)
    groupe = Groupe(etudiant.get_prenom_etudiant(), 4, num_evaluation)
    appartenance_existante = (db.session.query(Appartenir).join(Groupe).filter(Appartenir.id_etudiant == id_etudiant,Groupe.num_evaluation == num_evaluation).first())
    if appartenance_existante:
        flash("Vous appartenez déjà à un groupe pour cette évaluation.","warning")
        return redirect(url_for("rejoindre_groupe",id_etudiant=id_etudiant,num_evaluation=num_evaluation))
    try:
        groupe.add()
        db.session.commit()
        appartenir = Appartenir(id_etudiant=id_etudiant, id_groupe=groupe.get_id_groupe())
        all_appartenir_etudiant = session.query(Appartenir).filter_by(id_groupe=groupe.get_id_groupe()).all()
        for appartenir in all_appartenir_etudiant:
            if appartenir.get_id_etudiant() == id_etudiant and appartenir.get_id_groupe() != groupe.get_id_groupe() and appartenir.get_groupe(appartenir.get_id_groupe()).get_num_evaluation() == num_evaluation:
                appartenir.delete()
                db.session.commit()
        appartenir.add()
        db.session.commit()
        flash("Opération réussie, vous avez créé le groupe : " + groupe.get_nom_groupe() +".", "success")
    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de la création du groupe : " + str(e), "danger")
    return redirect(url_for('rejoindre_groupe', id_etudiant=id_etudiant, num_evaluation=num_evaluation, est_etudiant=isinstance(current_user, Etudiant)))

@app.route("/etudiant/<int:id_etudiant>/eraser-groupe/<int:num_evaluation>/", methods=["POST"])
@etudiant_required
def eraser_groupe(id_etudiant, num_evaluation):
    lien = (
        db.session.query(Appartenir).join(Groupe).filter(Appartenir.id_etudiant == id_etudiant).filter(Groupe.num_evaluation == num_evaluation).first())

    if lien is None:
        flash("Vous n'appartenez à aucun groupe pour cette évaluation.", "warning")
        return redirect(url_for("rejoindre_groupe", id_etudiant=id_etudiant, num_evaluation=num_evaluation))

    groupe = lien.get_relation_groupe()
    lien.delete()
    db.session.flush()
    nb_membres = db.session.query(Appartenir).filter_by(id_groupe=groupe.id_groupe).count()
    if nb_membres == 0:
        groupe.delete()
    db.session.commit()
    return redirect(url_for("rejoindre_groupe", id_etudiant=id_etudiant, num_evaluation=num_evaluation,est_etudiant=isinstance(current_user, Etudiant)))

@app.route("/etudiant/<int:id_etudiant>/notes-par-competences/")
@etudiant_required()
def notes_par_competences(id_etudiant):
    etudiant = Etudiant.get_one_or_404(id_etudiant)
    competences = Competence.all()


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
            coeff = ressource.get_coef_ressource(competence.get_num_competence())
            ressources_data.append({"nom_ressource": ressource.get_nom_ressource(), "note": note, "coeff": coeff})

        data.append({"competence": competence.get_nom_competence(), "moyenne": moyenne_c, "rang": rang, "ressources": ressources_data})

    return render_template("notes_par_competences.html", etudiant=etudiant, competences=data, moyenne_generale=moyenne_generale,
                           moyenne_promo=moyenne_promo_generale, max_promo=max_promo, min_promo=min_promo, est_etudiant=isinstance(current_user, Etudiant), title="Notes par compétences",
                           subtitle="", id_etudiant=etudiant.get_id_etudiant())

@app.route("/etudiant/<int:id_etudiant>/dernieres-notes/")
@etudiant_required()
def dernieres_notes(id_etudiant):
    les_evaluations = Evaluation.all()
    etudiant = session.query(Etudiant).filter_by(id_etudiant=id_etudiant).first()
    list_evals_bonne_annee = []
    for evaluation in les_evaluations:
        ressource = evaluation.get_ressource()
        if ressource.get_promo_cible() == etudiant.get_annee_but():
            list_evals_bonne_annee.append(evaluation)
    date_min_evaluations = date.today() - relativedelta(years=1)
    evaluations = [evaluation for evaluation in list_evals_bonne_annee if evaluation.get_date() > date_min_evaluations]
    non_sae = [evaluation_non_sae for evaluation_non_sae in evaluations if evaluation_non_sae.get_ressource() and evaluation_non_sae.get_ressource().ressource_est_sae() == False]
    sae = [evaluation_sae for evaluation_sae in evaluations if evaluation_sae.get_ressource() and evaluation_sae.get_ressource().ressource_est_sae() == True]
    return render_template("dernieres_notes.html", eval_sae=sae, eval_non_sae=non_sae, id_etudiant=id_etudiant, est_etudiant=isinstance(current_user, Etudiant), title="Dernières notes", subtitle="")

@app.route("/etudiant/<int:id_etudiant>/evaluations/<int:num_evaluation>/statistiques")
@etudiant_required
def pop_up_statistiques(id_etudiant, num_evaluation):
    les_evaluations = Evaluation.all()
    etudiant = Etudiant.get_one(id_etudiant)
    list_evals_bonne_annee = []
    for evaluation in les_evaluations:
        ressource = evaluation.get_ressource()
        if ressource.get_promo_cible() == etudiant.get_annee_but():
            list_evals_bonne_annee.append(evaluation)
    evaluations = [evaluation for evaluation in list_evals_bonne_annee if
                   evaluation.get_date() > datetime.now().date() - relativedelta(year=1)]
    non_sae = [evaluation_non_sae for evaluation_non_sae in evaluations if evaluation_non_sae.get_ressource() and evaluation_non_sae.get_ressource().ressource_est_sae() == False]
    sae = [evaluation_sae for evaluation_sae in evaluations if evaluation_sae.get_ressource() and evaluation_sae.get_ressource().ressource_est_sae() == True]

    note_eleve=Recevoir.get_one(id_etudiant, num_evaluation).get_note_finale()
    note_auto_eval=ObtenirTotal.get_one(id_etudiant, num_evaluation).get_note_auto_eval()
    evaluation=Evaluation.get_one(num_evaluation)
    moyenne_eval=evaluation.moyenne_evaluation()
    note_min=evaluation.min_promo()
    note_max=evaluation.max_promo()
    etudiant=Etudiant.get_one(id_etudiant)
    evolutions_competences=etudiant.evolution_moyenne_competence(evaluation)
    next_url = request.args.get("next")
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
                           evolutions_competences=evolutions_competences,
                           next_url=next_url,
                           est_etudiant=isinstance(current_user, Etudiant),
                           title="Statistiques", subtitle="")

@app.route("/etudiant/<int:id_etudiant>/evaluations/<int:num_evaluation>/git")
@etudiant_required()
def pop_up_afficher_git(id_etudiant, num_evaluation):
    evaluation = Evaluation.get_one(num_evaluation)
    lien_git = evaluation.get_lien_git_etudiant(id_etudiant)
    next_url = request.args.get("next")
    return render_template("pop_up_afficher_git.html",
                           id_etudiant=id_etudiant,
                           evaluation=evaluation,
                           lien_git=lien_git,
                           next_url=next_url,
                           est_etudiant=isinstance(current_user, Etudiant),
                           title="Lien Git", subtitle="")

@app.route("/etudiant/<int:id_etudiant>/notes-par-ressources/")
@etudiant_required()
def notes_par_ressource(id_etudiant):
    etudiant = Etudiant.get_one(id_etudiant)
    annee_but = etudiant.get_annee_but()
    les_ressources = session.query(Ressource).filter_by(promo_cible = annee_but).all()
    return render_template("notes_par_ressources.html", ressources=les_ressources, id_etudiant=id_etudiant, est_etudiant=isinstance(current_user, Etudiant), title="Notes par ressources", subtitle="")

@app.route("/etudiant/<int:id_etudiant>/notes-par-sae/")
@etudiant_required()
def notes_par_sae(id_etudiant):
    les_sae = Ressource.all()
    etudiant = Etudiant.get_one(id_etudiant)
    return render_template("notes_par_sae.html", saes=les_sae, etudiant=etudiant, id_etudiant=id_etudiant, est_etudiant=isinstance(current_user, Etudiant), title="Notes par SAE", subtitle="")

@app.route("/etudiant/<int:id_etudiant>/notes-par-sae/<int:num_evaluation>/feedback")
@etudiant_required()
def consulter_feedback(id_etudiant, num_evaluation):
    etudiant=Etudiant.get_one(id_etudiant)
    evaluation=Evaluation.get_one(num_evaluation)
    recevoir=Recevoir.get_one(id_etudiant, num_evaluation)
    if recevoir is not None:
        feedback=recevoir.get_feedback()
        return render_template("consulter_feedback.html", etudiant=etudiant, evaluation=evaluation, feedback=feedback, id_etudiant=etudiant.get_id_etudiant(),est_etudiant=isinstance(current_user, Etudiant), title="Feedback", subtitle="")
    return redirect(url_for("notes_par_sae", id_etudiant=id_etudiant))

@app.route("/etudiant/<int:id_etudiant>/<string:vue_associe>/bareme/<int:num_evaluation>/")
@etudiant_required()
def bareme_evaluation(id_etudiant, num_evaluation, vue_associe):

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
        for app in groupe.relation_appartenir:
            membres_groupe.append(app.get_relation_etudiant())
    else:
        membres_groupe = [etudiant]

    form = BaremeForm(evaluation)

    return render_template("bareme_evaluation.html",form=form, evaluation=evaluation,
                           etudiant=etudiant,groupe=groupe, membres_groupe=membres_groupe,
                           id_etudiant=id_etudiant, title="Barème ", subtitle=evaluation.get_nom_evaluation(),
                           vue_associe=vue_associe, ObtenirCritere=ObtenirCritere, ObtenirCritereGroupe=ObtenirCritereGroupe,
                           ObtenirLivrable=ObtenirLivrable, ObtenirLivrableGroupe=ObtenirLivrableGroupe,
                           ObtenirBonus=ObtenirBonus, ObtenirBonusGroupe=ObtenirBonusGroupe)

@app.route("/etudiant/<int:id_etudiant>/<string:vue_associe>/bareme-apercu/<int:num_evaluation>/")
def bareme_apercu(num_evaluation, id_etudiant, vue_associe):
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
        for app in groupe.relation_appartenir:
            membres_groupe.append(app.get_relation_etudiant())

    form = BaremeForm(evaluation)

    return render_template("bareme_apercu.html",form=form, evaluation=evaluation,
                           etudiant=etudiant,groupe=groupe, membres_groupe=membres_groupe,
                           id_etudiant=id_etudiant, title="Barème ", subtitle=evaluation.get_nom_evaluation(),
                           vue_associe=vue_associe)

@app.route("/etudiant/<int:id_etudiant>/retour/<string:vue_associe>/")
def retour_vue_associe(id_etudiant, vue_associe):
    return redirect(url_for(vue_associe, id_etudiant=id_etudiant))

@app.route("/professeur/update-evaluation/<int:num_evaluation>/promo/<int:promo_cible>/")
@enseignant_required
def update_evaluation(promo_cible, num_evaluation):
    eval = Evaluation.get_one(num_evaluation)
    form = CreerEvaluationForm(promo_cible, nom_evaluation=eval.get_nom_evaluation(),
                               coef_evaluation=eval.get_coef(),
                               combo_box_ressource=eval.get_ressource().get_nom_ressource())
    return render_template("update_eval_simple.html",est_enseignant=isinstance(current_user, Enseignant), title="Gérer les évaluations", subtitle="Créer une évaluation simple", form=form, promo_cible=promo_cible, num_evaluation=num_evaluation)


@app.route("/update-evaluation/<int:num_evaluation>/promo/<int:promo_cible>/", methods=("POST",))
@enseignant_required
def save_eval_simple(num_evaluation, promo_cible):
    evaluation = Evaluation.get_one(num_evaluation)
    form = CreerEvaluationForm(promo_cible)
    if form.validate_on_submit():
        try:
            evaluation.set_nom_evaluation(form.nom_evaluation.data)
            evaluation.set_coef(form.coef_evaluation.data)
            evaluation.set_id_ressource(form.combo_box_ressource.data)
            db.session.commit()
            flash("Opération réussie.", "success")
        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de la mise à jour de l'évaluation : " + str(e), "danger")
        return redirect(url_for('rechercher_evaluation', promo_cible=promo_cible))
    return render_template("update_eval_simple.html",est_enseignant=isinstance(current_user, Enseignant), title="Gérer les évaluations", subtitle="Mettre à jour une évaluation simple", form=form, promo_cible=promo_cible, num_evaluation=num_evaluation)


@app.route("/delete-evaluation/<int:num_evaluation>/promo/<int:promo_cible>/")
@enseignant_required
def delete_evaluation(num_evaluation, promo_cible):
    les_ressources = Ressource.all()
    eval = Evaluation.get_one(num_evaluation)
    return render_template("pop_up_supprimer_eval_simple.html",est_enseignant=isinstance(current_user, Enseignant), title="Gérer les évaluations",ressources=les_ressources,  subtitle="Rechercher une évaluation", promo_cible=promo_cible, eval=eval)
    evaluation = Evaluation.get_one(num_evaluation)
    return render_template("pop_up_supprimer_eval_simple.html", title="Gérer les évaluations",ressources=les_ressources,  subtitle="Rechercher une évaluation", promo_cible=promo_cible, eval=evaluation)
    

@app.route("/erase-evaluation/<int:num_evaluation>/promo/<int:promo_cible>/", methods=("POST","GET"))
@enseignant_required
def erase_evaluation(num_evaluation, promo_cible):
    evaluation = session.query(Evaluation).filter_by(num_evaluation=num_evaluation).first()
    try:
        db.session.query(ObtenirCritereGroupe).filter_by(num_evaluation=num_evaluation).delete()
        db.session.query(ObtenirCritere).filter_by(num_evaluation=num_evaluation).delete()
        if Bonus.get_one(num_evaluation):
            id_bonus=Bonus.get_one(num_evaluation).get_id_bonus()
            db.session.query(ObtenirBonusGroupe).filter_by(id_bonus=id_bonus).delete()
            db.session.query(ObtenirBonus).filter_by(id_bonus=id_bonus).delete()
        db.session.query(Bonus).filter_by(num_evaluation=num_evaluation).delete()
        if Livrable.get_one(num_evaluation):
            id_livrable=Livrable.get_one(num_evaluation).get_id_livrable()
            db.session.query(ObtenirLivrableGroupe).filter_by(id_livrable=id_livrable).delete()
            db.session.query(ObtenirLivrable).filter_by(id_livrable=id_livrable).delete()
        db.session.query(ObtenirTotal).filter_by(num_evaluation=num_evaluation).delete()
        db.session.query(Remplir).filter_by(num_evaluation=num_evaluation).delete()
        db.session.query(Recevoir).filter_by(num_evaluation=num_evaluation).delete()
        db.session.query(Critere).filter_by(num_evaluation=num_evaluation).delete()
        db.session.query(Bonus).filter_by(num_evaluation=num_evaluation).delete()
        db.session.query(Livrable).filter_by(num_evaluation=num_evaluation).delete()
        db.session.commit()

        db.session.delete(evaluation)
        db.session.commit()
        flash("Évaluation supprimée avec succès.", "success")
    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de la suppression de l'évaluation : " + str(e), "danger")
    return redirect(url_for('rechercher_evaluation', promo_cible=promo_cible))


@app.route("/professeur/creer-evaluation/<int:promo_cible>/")
@enseignant_required()
def creer_evaluation_menu(promo_cible):
    form = CreerEvaluationForm(promo_cible)
    return render_template("creer_eval_simple.html",est_enseignant=isinstance(current_user, Enseignant), title="Gérer les évaluations", subtitle="Créer une évaluation simple", form=form, promo_cible=promo_cible)

@app.route('/creer-evaluation/<int:promo_cible>', methods =("POST" ,))
@enseignant_required()
def insert_eval_simple(promo_cible):
    un_form = CreerEvaluationForm(promo_cible)
    if un_form.validate_on_submit():
        try :
            inserted_evaluation = Evaluation(nom_evaluation=un_form.nom_evaluation.data,
                                   coef_evaluation=un_form.coef_evaluation.data,
                                   id_ressource=un_form.combo_box_ressource.data,
                                   description_evaluation="",
                                   date_creation=datetime.now().date(),
                                   git_demande=False)
            db.session.add(inserted_evaluation)
            db.session.commit()
            flash("Opération réussie.", "success")

        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de l'insertion de l'évaluation : " + str(e), "danger")

        return redirect(url_for('main_professeur'))
    return render_template("creer_eval_simple.html",est_enseignant=isinstance(current_user, Enseignant), title="Gérer les évaluations", subtitle="Créer une évaluation simple", form=un_form, promo_cible=promo_cible)


@app.route("/professeur/creer-sae/<int:promo_cible>/", defaults={'key_evaluation': None})
@app.route("/professeur/creer-sae/<int:promo_cible>/<string:key_evaluation>/")
@enseignant_required()
def creer_sae_menu(promo_cible, key_evaluation):
    if key_evaluation is None:
        evaluation = Evaluation(nom_evaluation="", description_evaluation="",
                                date_creation=datetime.now().date(),
                                coef_evaluation=1, git_demande=False, id_ressource=0)
        key_evaluation = 'new_sae'
        cache.set(key_evaluation, evaluation, timeout=3000)
    else:
        evaluation = cache.get(key_evaluation)
    print(evaluation)
    is_new = Evaluation.sae_is_new()
    checkbox_git_demande = 'O' if evaluation.get_git_demande() else 'N'
    form_creer_sae = CreerSaeForm(promo_cible, nom_sae=evaluation.get_nom_evaluation(),
                                  coef_sae=evaluation.get_coef(),
                                  combo_box_ressource=evaluation.get_ressource(),
                                  description=evaluation.get_description()
                                  , checkbox_demander_git=checkbox_git_demande)
    engroupe = evaluation.get_ressource().ressource_est_en_groupe() if evaluation.get_ressource() else False
    form_ajouter_critere = AjouterCritereForm(engroupe=engroupe)
    form_ajouter_livrable = AjouterLivrableForm(engroupe=engroupe)
    form_ajouter_bonus = AjouterBonusForm(engroupe=engroupe)
    print(evaluation.relation_critere)
    print(evaluation.get_relation_critere())
    return render_template("creer_sae.html", title="Gérer les évaluations", subtitle="Créer une SAE", form_creer_sae=form_creer_sae, 
                           form_ajouter_critere=form_ajouter_critere,
                           form_ajouter_livrable=form_ajouter_livrable, form_ajouter_bonus=form_ajouter_bonus,
                           promo_cible=promo_cible, key_evaluation=key_evaluation, evaluation=evaluation, sae_is_new=is_new, est_enseignant=isinstance(current_user, Enseignant))


@app.route("/professeur/creer-sae/redirect/retour/<int:promo_cible>/")
@enseignant_required()
def retour_creer_sae(promo_cible):
    if Evaluation.sae_is_new():
        return redirect(url_for('main_professeur'))
    else:
        cache.delete('new_sae')
        return redirect(url_for('rechercher_evaluation', promo_cible=promo_cible))

@app.route("/professeur/creer-sae/put_in_cache/<int:promo_cible>/eval/<int:num_evaluation>/")
@enseignant_required()
def put_in_cache_sae(promo_cible, num_evaluation):
    evaluation = db.session.query(Evaluation).options(
        joinedload(Evaluation.relation_critere),
        joinedload(Evaluation.relation_livrables),
        joinedload(Evaluation.relation_bonus),
        # Ajoutez toutes vos relations
    ).filter_by(num_evaluation=num_evaluation).first()
    if not evaluation:
        flash("Évaluation introuvable.", "danger")
        return redirect(url_for('rechercher_evaluation', promo_cible=promo_cible))  
    key_evaluation = evaluation.set_key_eval_in_cache()
    return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))


@app.route("/professeur/creer-sae/modif-info/<int:promo_cible>/<string:key_evaluation>/", methods=("POST",))
@enseignant_required()
def modif_info_sae(promo_cible, key_evaluation):
    evaluation = cache.get(key_evaluation)
    form_creer_sae = CreerSaeForm(promo_cible)
    if form_creer_sae.validate_on_submit():
        print(form_creer_sae.checkbox_demander_git.data)
        all_eval_name = session.query(Evaluation.nom_evaluation).all()
        if evaluation.get_nom_evaluation() in all_eval_name:
            flash ("Le nom de l'évaluation existe déjà. Veuillez en choisir un autre.", "danger")
            return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))
        evaluation.set_nom_evaluation(form_creer_sae.nom_sae.data)
        evaluation.set_coef(form_creer_sae.coef_sae.data)
        evaluation.set_id_ressource(form_creer_sae.combo_box_ressource.data)
        evaluation.set_description(form_creer_sae.description.data)
        evaluation.set_git_demande(True if form_creer_sae.checkbox_demander_git.data == 'O' else False)
        session.commit()
        cache.set(key_evaluation, evaluation, timeout=3000)
        flash("Informations mises à jour avec succès.", "success")
    return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))

@app.route("/professeur/creer-sae/ajouter-critere/<int:promo_cible>/<string:key_evaluation>/", methods=("POST",))
@enseignant_required()
def ajouter_critere_sae(promo_cible, key_evaluation):
    evaluation = cache.get(key_evaluation)
    engroupe = evaluation.get_ressource().ressource_est_en_groupe() if evaluation.get_ressource() else False
    form_ajouter_critere = AjouterCritereForm(engroupe=engroupe)
    if form_ajouter_critere.validate_on_submit():

        engroupe = form_ajouter_critere.mode_eval.data

        print(form_ajouter_critere.mode_eval.data)

        if form_ajouter_critere.nbr_points_critere.data <= 0 or form_ajouter_critere.nbr_points_critere.data >= 1000:
            
            flash("Le barème du critere doit être supérieur à 0 et inferieur à 1000.", "danger")
            return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))
        
        critere = Critere(id_critere=Critere.get_available_id() , num_evaluation=evaluation.get_num_evaluation(),
                          nom_critere=form_ajouter_critere.nom_critere.data,
                          bareme_critere=form_ajouter_critere.nbr_points_critere.data,
                          mode_evaluation=engroupe,
                          num_apprentissage=form_ajouter_critere.acs_associe.data)
        
        evaluation.get_relation_critere().append(critere)
        cache.set(key_evaluation, evaluation, timeout=3000)    
        flash(f"Critère {critere.get_nom_critere()} ajouté avec succès.", "success")

    return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))

@app.route("/professeur/creer-sae/supprimer-cirtere/<int:promo_cible>/<string:key_evaluation>/<int:id_critere>/")
@enseignant_required()
def supprimer_critere_sae(key_evaluation, promo_cible,id_critere):
    evaluation = cache.get(key_evaluation)
    critere_to_remove = None
    for critere in evaluation.get_relation_critere():
        if critere.get_id_critere() == id_critere:
            critere_to_remove = critere
            break
    if critere_to_remove:
        evaluation.get_relation_critere().remove(critere_to_remove)
        cache.set(key_evaluation, evaluation, timeout=3000)
        flash(f"Critère {critere_to_remove.get_nom_critere()} supprimé avec succès.", "success")
    return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))

@app.route("/professeur/creer-sae/ajouter-livrable/<int:promo_cible>/<string:key_evaluation>/", methods=("POST",))
@enseignant_required()
def ajouter_livrable_sae(promo_cible, key_evaluation):
    evaluation = cache.get(key_evaluation)
    engroupe = evaluation.get_ressource().ressource_est_en_groupe() if evaluation.get_ressource() else False
    form_ajouter_livrable = AjouterLivrableForm(engroupe=engroupe)
    if form_ajouter_livrable.validate_on_submit():
        engroupe = form_ajouter_livrable.mode_eval.data
        if form_ajouter_livrable.nbr_points_livrable.data <= 0 or form_ajouter_livrable.nbr_points_livrable.data >= 1000:
            flash("Le barème du livrable doit être supérieur à 0 et inferieur à 1000.", "danger")
            return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))
        livrable = Livrable(id_livrable=Livrable.get_available_id() ,num_evaluation=evaluation.get_num_evaluation(),
                           description_livrable=form_ajouter_livrable.nom_livrable.data,
                          bareme_livrable=form_ajouter_livrable.nbr_points_livrable.data,
                          mode_evaluation=engroupe)

        evaluation.get_relation_livrables().append(livrable)
        cache.set(key_evaluation, evaluation, timeout=3000)
        flash(f"Un nouveau livrable a été ajouté avec succès.", "success")
    return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))

@app.route("/professeur/creer-sae/supprimer-livrable/<int:promo_cible>/<string:key_evaluation>/<int:id_livrable>/")
@enseignant_required()
def supprimer_livrable_sae(key_evaluation, promo_cible,id_livrable):
    evaluation = cache.get(key_evaluation)
    livrable_to_remove = None
    for livrable in evaluation.get_relation_livrables():
        if livrable.get_id_livrable() == id_livrable:
            livrable_to_remove = livrable
            break
    if livrable_to_remove:
        evaluation.get_relation_livrables().remove(livrable_to_remove)
        cache.set(key_evaluation, evaluation, timeout=3000)
        flash(f"livrable supprimé avec succès.", "success")
    return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))

@app.route("/professeur/creer-sae/ajouter-bonus/<int:promo_cible>/<string:key_evaluation>/", methods=("POST",))
@enseignant_required()
def ajouter_bonus_sae(promo_cible, key_evaluation):
    evaluation = cache.get(key_evaluation)
    engroupe = evaluation.get_ressource().ressource_est_en_groupe() if evaluation.get_ressource() else False
    form_ajouter_bonus = AjouterBonusForm(engroupe=engroupe)
    if form_ajouter_bonus.validate_on_submit():
        engroupe = form_ajouter_bonus.mode_eval.data
        if form_ajouter_bonus.nbr_points_bonus.data <= 0 or form_ajouter_bonus.nbr_points_bonus.data >= 1000:
            flash("Le barème du bonus doit être supérieur à 0 et inferieur à 1000.", "danger")
            return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))
        bonus = Bonus(id_bonus=Bonus.get_available_id() ,num_evaluation=evaluation.get_num_evaluation(),
                           description_bonus=form_ajouter_bonus.nom_bonus.data,
                          bareme_bonus=form_ajouter_bonus.nbr_points_bonus.data,
                          mode_evaluation=engroupe)

        evaluation.get_relation_bonus().append(bonus)
        cache.set(key_evaluation, evaluation, timeout=3000)
        flash(f"Un nouveau bonus a été ajouté avec succès.", "success")
    return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))

@app.route("/professeur/creer-sae/supprimer-bonus/<int:promo_cible>/<string:key_evaluation>/<int:id_bonus>/")
@enseignant_required()
def supprimer_bonus_sae(key_evaluation, promo_cible,id_bonus):
    evaluation = cache.get(key_evaluation)
    bonus_to_remove = None
    for bonus in evaluation.get_relation_bonus():
        if bonus.get_id_bonus() == id_bonus:
            bonus_to_remove = bonus
            break
    if bonus_to_remove:
        evaluation.get_relation_bonus().remove(bonus_to_remove)
        cache.set(key_evaluation, evaluation, timeout=3000)
        flash(f"bonus supprimé avec succès.", "success")
    return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))


@app.route("/professeur/creer-sae/ajouter-sae/<int:promo_cible>/<string:key_evaluation>/", methods=("POST","GET"))
@enseignant_required()
def inserer_sae(promo_cible, key_evaluation):
    cached_evaluation = cache.get(key_evaluation)
    if cached_evaluation.get_nom_evaluation() == "":
        flash("Le nom de la SAE ne peut pas être vide.", "danger")
        return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))


    if cached_evaluation.get_relation_critere() == [] and cached_evaluation.get_relation_livrables() == [] and cached_evaluation.get_relation_bonus() == []:
        flash("Une SAE doit contenir au moins un critère ou un livrable ou bonus.", "danger")
        return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))

    allevalnum = [evaluation.get_num_evaluation() for evaluation in session.query(Evaluation).all()]

    if cached_evaluation.get_num_evaluation() in allevalnum:
        try:

            existing_eval = session.query(Evaluation).filter_by(
                num_evaluation=cached_evaluation.get_num_evaluation()
            ).first()

            session.commit()


            existing_eval.set_nom_evaluation(cached_evaluation.get_nom_evaluation())
            existing_eval.set_description(cached_evaluation.get_description())
            existing_eval.set_coef(cached_evaluation.get_coef())
            existing_eval.set_id_ressource(cached_evaluation.get_id_ressource())
            existing_eval.set_git_demande(cached_evaluation.get_git_demande())
            
            for crit_to_delete in existing_eval.get_relation_critere():
                db.session.delete(crit_to_delete)
                db.session.flush()

            for critere in cached_evaluation.get_relation_critere():
                critere.set_num_evaluation(existing_eval.get_num_evaluation())
                new_critere = Critere(
                    id_critere=critere.get_id_critere(),
                    num_evaluation=critere.get_num_evaluation(),
                    nom_critere=critere.get_nom_critere(),
                    bareme_critere=critere.get_bareme_critere(),
                    mode_evaluation=critere.get_mode_evaluation(),
                    num_apprentissage=critere.get_num_apprentissage()
                )
                db.session.add(new_critere)
                db.session.flush()

            for livrable_to_delete in existing_eval.get_relation_livrables():
                db.session.delete(livrable_to_delete)
                db.session.flush()

            for livrable in cached_evaluation.get_relation_livrables():
                livrable.set_num_evaluation(existing_eval.get_num_evaluation())
                new_livrable = Livrable(
                    id_livrable=livrable.get_id_livrable(),
                    num_evaluation=livrable.get_num_evaluation(),
                    description_livrable=livrable.get_description_livrable(),
                    bareme_livrable=livrable.get_bareme_livrable(),
                    mode_evaluation=livrable.get_mode_evaluation()
                )
                db.session.add(new_livrable)
                db.session.flush()

            for bonus_to_delete in existing_eval.get_relation_bonus():
                db.session.delete(bonus_to_delete)
                db.session.flush()
            
            for bonus in cached_evaluation.get_relation_bonus():
                bonus.set_num_evaluation(existing_eval.get_num_evaluation())
                new_bonus = Bonus(
                    id_bonus=bonus.get_id_bonus(),
                    num_evaluation=bonus.get_num_evaluation(),
                    description_bonus=bonus.get_description_bonus(),
                    bareme_bonus=bonus.get_bareme_bonus(),
                    mode_evaluation=bonus.get_mode_evaluation()
                )
                db.session.add(new_bonus)
                db.session.flush()

            session.commit()

            flash("modifiction effective.", "success")
        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de la mise à jour de la SAE : " + str(e), "danger")
            return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))
        cache.delete(key_evaluation)
        return redirect(url_for('rechercher_evaluation', promo_cible=promo_cible))
    else :
        try :
            db.session.add(cached_evaluation)
            db.session.commit()
            flash("nouvelle Sae " + cached_evaluation.get_nom_evaluation() + " créer", "success")
        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de l'insertion de la SAE : " + str(e), "danger")
            return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))
        cache.delete(key_evaluation)
        return redirect(url_for('main_professeur'))

@app.route("/professeur/gerer-acs/")
@enseignant_required()
def gerer_acs():
    apprentissages = Apprentissage.all()
    return render_template("gerer_acs.html",est_enseignant=isinstance(current_user, Enseignant), title="Gérer les apprentissages critiques", subtitle="", apprentissages=apprentissages)

@app.route('/professeur/creer-ACS/')
@enseignant_required()
def creer_acs():    
    form_creer_acs = CreerACSForm()
    return render_template("creer_acs.html",est_enseignant=isinstance(current_user, Enseignant), title="Gérer les évaluations", subtitle="Créer une ACS", form_creer_acs=form_creer_acs)

@app.route('/professeur/modif-ACS/<string:num_apprentissage>/')
@enseignant_required()
def modif_acs(num_apprentissage):
    app = session.query(Apprentissage).filter_by(num_apprentissage=num_apprentissage).first()    
    form_creer_acs = CreerACSForm(
        nom_acs=app.num_apprentissage,
        description_acs=app.desc_apprentissage,
        combo_box_competences=app.num_competence
    )
    return render_template("update_acs.html", title="Gérer les évaluations", subtitle="Créer une ACS", est_enseignant=isinstance(current_user, Enseignant),
                           form_creer_acs=form_creer_acs, num_apprentissage=app.num_apprentissage)

@app.route('/professeur/update-ACS/<string:num_apprentissage>/', methods=("POST",))
@enseignant_required()
def update_acs(num_apprentissage):
    app = Apprentissage.get_one(num_apprentissage)
    form_creer_acs = CreerACSForm(
        nom_acs=app.get_num_apprentissage(),
        description_acs=app.get_description_apprentissage(),
        combo_box_competences=app.get_num_competence()
    )
    if form_creer_acs.validate_on_submit():
        try:
            app.set_description_apprentissage(form_creer_acs.description_acs.data)
            app.set_num_competence(form_creer_acs.combo_box_competences.data)
            db.session.commit()
            flash("Opération réussie.", "success")
        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de la mise à jour de l'ACS : " + str(e), "danger")
            return redirect(url_for('gerer_acs'))
    return render_template("update_acs.html",est_enseignant=isinstance(current_user, Enseignant), title="Gérer les évaluations", subtitle="Mettre à jour une ACS", form_creer_acs=form_creer_acs, num_apprentissage=num_apprentissage)


@app.route('/professeur/pop_up-supprimer-ACS/<string:num_apprentissage>/')
@enseignant_required()
def pop_up_supprimer_acs(num_apprentissage):
    apprentissage = Apprentissage.get_one(num_apprentissage)
    return render_template("pop_up_supprimer_acs.html",est_enseignant=isinstance(current_user, Enseignant), title="Gérer les apprentissages critiques", subtitle="", apprentissage=apprentissage)


@app.route('/professeur/erase_acs/<string:num_apprentissage>/', methods=("POST","GET"))
@enseignant_required()
def erase_acs(num_apprentissage):
    apprentissage = Apprentissage.get_one(num_apprentissage)
    try:
        db.session.delete(apprentissage)
        db.session.commit()
        flash("Apprentissage critique supprimé avec succès.", "success")
    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de la suppression de l'apprentissage critique : " + str(e), "danger")
    return redirect(url_for('gerer_acs'))
    


@app.route('/professeur/insert-ACS/', methods =("POST" ,))
@enseignant_required()
def insert_acs():
    form_creer_acs = CreerACSForm()
    if form_creer_acs.validate_on_submit():
        try :
            if Apprentissage.get_one(form_creer_acs.nom_acs.data) is not None:
                flash(f"L'ACS {form_creer_acs.nom_acs.data} existe déjà., veuillé changer le nom", "danger")
            else:
                inserted_acs = Apprentissage(
                    num_apprentissage=form_creer_acs.nom_acs.data,
                    desc_apprentissage=form_creer_acs.description_acs.data,
                    num_competence=form_creer_acs.combo_box_competences.data
                )
                db.session.add(inserted_acs)
                db.session.commit()
                flash(f"Opération réussie., apprentissage {inserted_acs.get_num_apprentissage()} créer avec sucess", "success")

        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de l'insertion de l'ACS : " + str(e), "danger")
        return redirect(url_for('gerer_acs'))
    return render_template("creer_acs.html",est_enseignant=isinstance(current_user, Enseignant), title="Gérer les évaluations", subtitle="Créer une ACS", form_creer_acs=form_creer_acs)


@app.route("/professeur/noter-etudiant/<int:num_evaluation>/")
@enseignant_required
def noter_etudiant(num_evaluation):
    evaluation = Evaluation.get_one(num_evaluation)
    all_recevoir = session.query(Recevoir).filter_by(num_evaluation=num_evaluation).all()
    etudiant_a_retirer =  {etudiant_note.get_etudiant(etudiant_note.get_id_etudiant()) for etudiant_note in all_recevoir}
    form_noter_etudiant = NoterEtudiantForm(promo_cible=evaluation.get_ressource().get_promo_cible(), etudiants_a_retirer=etudiant_a_retirer)
    return render_template("noter_etudiants.html", form=form_noter_etudiant, etudiants_note=all_recevoir, evaluation=evaluation,est_enseignant=isinstance(current_user, Enseignant),  title="Noter les étudiants", subtitle="")


@app.route("/professeur/noter-groupe/<int:num_evaluation>/")
@enseignant_required
def noter_groupe(num_evaluation):
    evaluation = Evaluation.get_one(num_evaluation)
    all_groupe = session.query(Groupe).filter_by(num_evaluation=num_evaluation).all()
    groupe_a_retier =  {groupe.get_id_groupe() for groupe in all_groupe if groupe.get_note_groupe() is not None}
    groupe_note = [groupe for groupe in all_groupe if groupe.get_note_groupe() is not None]
    print(groupe_note)
    form_noter_groupe = NoterGroupeForm(evaluation.get_num_evaluation(), groupe_a_retirer=groupe_a_retier)
    return render_template("noter_groupe.html", form=form_noter_groupe, groupe_note=groupe_note, evaluation=evaluation,est_enseignant=isinstance(current_user, Enseignant),  title="Noter les groupes", subtitle="")



@app.route('/update_grille', methods=['POST'])
@enseignant_required()
def update_grille():
    data = request.get_json()  # get the JSON sent from JS
    if not data:
        flash("Aucune donnée reçue.", "danger")
        return jsonify({'success': False, 'error': str(e)})

    grille = data.get('grille', {})
    total_par_etudiant = data.get('total_par_etudiant', {})
    num_evaluation = data.get('num_evaluation', None)
    id_groupe = data.get('id_groupe', None)

    print(id_groupe + " id groupe dans update grille ")

    if num_evaluation is None:
        flash("Aucun ID d'évaluation fourni.", "danger")
        return jsonify({'success': False, 'error': str(e)})

    # --- Example: print to verify ---
    print('Grille:', grille)
    print('Total par étudiant:', total_par_etudiant)



    try:

        for critere in grille['criteres']:
            id_critere = critere['id_critere']
            note = critere['note']
            if critere.get('id_etu', None) != "0":
                print(critere.get('id_etu', None) + " ici ")
                print(critere)
                id_etu = critere['id_etu']
                obtenir_critere = ObtenirCritere.get_one(id_etu, num_evaluation, id_critere)
                print(obtenir_critere)
                if obtenir_critere:
                    obtenir_critere.set_note_critere(note)
                    db.session.commit()
                else:
                    new_obtenir_critere = ObtenirCritere(id_etudiant=id_etu,
                                                    id_critere=id_critere,
                                                    num_evaluation=num_evaluation,
                                                    note_critere_etudiant=note)
                    db.session.add(new_obtenir_critere)
                    db.session.commit()
            else:
                obtenir_critere_groupe = ObtenirCritereGroupe.get_one(id_groupe, num_evaluation, id_critere)
                if obtenir_critere_groupe:
                    obtenir_critere_groupe.set_note_critere(note)
                    db.session.commit()
                else:
                    new_obtenir_critere_groupe = ObtenirCritereGroupe(id_groupe=id_groupe,
                                                    id_critere=id_critere,
                                                    num_evaluation=num_evaluation,
                                                    note_critere_groupe=note)
                    db.session.add(new_obtenir_critere_groupe)
                    db.session.commit()


        for livrable in grille['livrables']:
            id_livrable = livrable['id_livrable']
            note = livrable['note']
            if livrable.get('id_etu', None) != "0":
                id_etu = livrable['id_etu']
                obtenir_livrable = ObtenirLivrable.get_one(id_etu, id_livrable)
                if obtenir_livrable:
                    obtenir_livrable.set_note_livrable(note)
                    db.session.commit()
                else:
                    new_obtenir_livrable = ObtenirLivrable(id_etudiant=id_etu,
                                                    id_livrable=id_livrable,
                                                    note_livrable_etudiant=note)
                    db.session.add(new_obtenir_livrable)
                    db.session.commit()
            else:
                obtenir_livrable_groupe = ObtenirLivrableGroupe.get_one(id_groupe, id_livrable)
                if obtenir_livrable_groupe:
                    obtenir_livrable_groupe.set_note_livrable(note)
                    db.session.commit()
                else:
                    new_obtenir_livrable_groupe = ObtenirLivrableGroupe(id_groupe=id_groupe,
                                                    id_livrable=id_livrable,
                                                    note_livrable_groupe=note)
                    db.session.add(new_obtenir_livrable_groupe)
                    db.session.commit()



        for bonus in grille['bonus']:
            id_bonus = bonus['id_bonus']
            note = bonus['note']
            if bonus.get('id_etu', None) != "0":
                id_etu = bonus['id_etu']
                obtenir_bonus = ObtenirBonus.get_one(id_etu, id_bonus)
                if obtenir_bonus:
                    obtenir_bonus.set_note_bonus(note)
                    db.session.commit()
                else:
                    obtenir_bonus = ObtenirBonus(id_etudiant=id_etu,
                                                    id_bonus=id_bonus,
                                                    note_bonus_etudiant=note)
                    db.session.add(obtenir_bonus)
                    db.session.commit()
            else:
                obtenir_bonus_groupe = ObtenirBonusGroupe.get_one(id_groupe, id_bonus)
                if obtenir_bonus_groupe:
                    obtenir_bonus_groupe.set_note_bonus(note)
                    db.session.commit()
                else:
                    new_obtenir_bonus_groupe = ObtenirBonusGroupe(id_groupe=id_groupe,
                                                    id_bonus=id_bonus,
                                                    note_bonus_groupe=note)
                    db.session.add(new_obtenir_bonus_groupe)
                    db.session.commit()

        # TODO prendre en compte les points git


        for id_etu, note_final in total_par_etudiant.items():
            if id_etu != "0":
                obtenir_total = ObtenirTotal.get_one(id_etu, num_evaluation)
                if obtenir_total:
                    obtenir_total.set_note_etudiant(note_final)
                    db.session.commit()
                else:
                    obtenir_total = ObtenirTotal(id_etudiant=id_etu,
                                        num_evaluation=num_evaluation,
                                        note_etu=note_final,
                                        note_auto_eval=0)
                    db.session.add(obtenir_total)
                    db.session.commit()
                print("obtenir_total mise a jour")
            else:
                groupe = Groupe.get_one(id_groupe)
                groupe.set_note_groupe(note_final)
                db.session.commit()

    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de la mise à jour de la grille : " + str(e), "danger")
        return jsonify({'success': False, 'error': str(e)})
    
    return jsonify({'success': True})


@app.route("/professeur/noter-sae-individuel/<int:num_evaluation>/etudiant/<int:id_etudiant>/", methods=("POST","GET"))
@enseignant_required()
def donner_note_final_individuel(num_evaluation, id_etudiant):
    note = ObtenirTotal.get_one(id_etudiant, num_evaluation).get_note_etudiant() if ObtenirTotal.get_one(id_etudiant, num_evaluation) else 0
    from_brareme = BaremeForm(evaluation=Evaluation.get_one(num_evaluation))
    total_pts = from_brareme.total_individuel
    note_final = (note / total_pts) * 20 
    try:
        recevoir = Recevoir.get_one(id_etudiant, num_evaluation)
        if recevoir:
            recevoir.set_note_finale(note_final)
            db.session.commit()
        else:
            new_recevoir = Recevoir(id_etudiant=id_etudiant,
                                   num_evaluation=num_evaluation,
                                   note_finale=round(note_final, 2))
            db.session.add(new_recevoir)
            db.session.commit()

        flash("Note finale insérée avec succès.", "success")
    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de l'insertion de la note finale : " + str(e), "danger")
    return redirect(url_for('noter_etudiant_menu_SAE_individuel', num_evaluation=num_evaluation))

@app.route("/professeur/noter-sae-groupe/<int:num_evaluation>/groupe/<int:id_groupe>/etudiant/<int:id_etudiant>/type-notation/<string:type_notation>", methods=("POST","GET"))
def donner_note_final_SAE_groupe(num_evaluation, type_notation , id_etudiant,  id_groupe):
    id_enseignant = current_user.get_id_enseignant()

    print("prof est " + str(id_enseignant))
    form_brareme = BaremeForm(evaluation=Evaluation.get_one(num_evaluation))    
    try :
        if type_notation == 'individuelle':
            if ObtenirTotal.get_one(id_etudiant, num_evaluation):
                totalpts = form_brareme.total_individuel
                note = ObtenirTotal.get_one(id_etudiant, num_evaluation).get_note_etudiant()  
                note_final = (note / totalpts) * 20 
            else:
                flash("Aucune note trouvée pour cet étudiant.", "danger")
                return redirect(url_for('noter_grille_SAE_groupe', num_evaluation=num_evaluation, id_groupe=id_groupe))

        elif type_notation == 'groupe' and id_groupe is not None:
            if Groupe.get_one(id_groupe).get_note_groupe() is not None:
                totalpts = form_brareme.total_groupe
                note = Groupe.get_one(id_groupe).get_note_groupe()
                note_final = (note / totalpts) * 20
            else:
                flash("Aucune note trouvée pour ce groupe.", "danger")
                return redirect(url_for('noter_grille_SAE_groupe', num_evaluation=num_evaluation, id_groupe=id_groupe))
            
        elif type_notation == 'equitable' and id_groupe is not None:
            groupe = Groupe.get_one(id_groupe)
            obtenir_total = ObtenirTotal.get_one(id_etudiant, num_evaluation)
            if groupe.get_note_groupe() and obtenir_total:

                note_groupe = groupe.get_note_groupe()
                note_individuelle = obtenir_total.get_note_etudiant()

                if note_groupe and note_individuelle:
                    totalpts_groupe = form_brareme.total_groupe
                    totalpts_individuel = form_brareme.total_individuel
                    note_final_groupe = (note_groupe / totalpts_groupe) * 20
                    note_final_individuel = (note_individuelle / totalpts_individuel) * 20
                    note_final = (note_final_individuel + note_final_groupe) / 2
            else:
                flash("Données insuffisantes pour calculer la note finale.", "danger")
                return redirect(url_for('noter_grille_SAE_groupe', num_evaluation=num_evaluation, id_groupe=id_groupe))

        
        else:
            flash("Données insuffisantes pour calculer la note finale.", "danger")
            return redirect(url_for('noter_grille_SAE_groupe', num_evaluation=num_evaluation, id_groupe=id_groupe))


        recevoir = Recevoir.get_one(id_etudiant, num_evaluation)

        if recevoir:
            recevoir.set_note_finale(note_final)
            db.session.commit()
        else:
            new_recevoir = Recevoir(id_etudiant=id_etudiant,
                                    num_evaluation=num_evaluation,
                                    note_finale=round(note_final, 2))
            db.session.add(new_recevoir)
            db.session.commit()
            
        flash("Note ajouté", "success") 

        if Remplir.get_one(id_etudiant, num_evaluation, id_enseignant):
            remplir = Remplir.get_one(id_etudiant, num_evaluation, id_enseignant)
            remplir.set_note_individuelle_choisi(type_notation)
            session.commit()
        else:
            new_remplir = Remplir(id_etudiant=id_etudiant,
                                num_evaluation=num_evaluation,
                                id_enseignant=id_enseignant,
                                note_individuelle_choisi=type_notation)
            db.session.add(new_remplir)
            db.session.commit()
        
        return redirect(url_for('noter_grille_SAE_groupe', num_evaluation=num_evaluation, id_groupe=id_groupe))
    
    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de l'insertion de la note finale : " + str(e), "danger")
        return redirect(url_for('noter_grille_SAE_groupe', num_evaluation=num_evaluation, id_groupe=id_groupe))

    

@app.route("/professeur/noter-sae-individuel/<int:num_evaluation>/", defaults={'id_etudiant':None}, methods=("POST","GET"))
@app.route("/professeur/noter-sae-individuel/<int:num_evaluation>/etudiant/<int:id_etudiant>", methods=("POST","GET"))
@enseignant_required
def noter_grille_SAE_individuel(num_evaluation, id_etudiant):
    evaluation = Evaluation.get_one(num_evaluation)

    from EvalO.model.grille_note import GrilleNoteEtudiantIndividuel

    note_critere = GrilleNoteEtudiantIndividuel(id_etudiant, num_evaluation)

    print(note_critere.get_grille_notes())

    if id_etudiant is not None:
        etudiant = Etudiant.get_one(id_etudiant)

        membres_groupe = [etudiant]

        form = BaremeForm(evaluation=evaluation)

        return render_template("grille_SAE_individuel.html",est_enseignant=isinstance(current_user, Enseignant), title="Noter les étudiants", subtitle="",
                               membres_groupe=membres_groupe, form=form, evaluation=evaluation, etudiant=etudiant, id_etudiant=etudiant.get_id_etudiant(),
                               note_critere=note_critere, ObtenirLivrable=ObtenirLivrable, ObtenirBonus=ObtenirBonus,
                               ObtenirTotal=ObtenirTotal, Recevoir=Recevoir)
    else:

        all_recevoir = session.query(Recevoir).filter_by(num_evaluation=num_evaluation).all()
        etudiant_a_retirer =  {etudiant_note.get_etudiant(etudiant_note.get_id_etudiant()) for etudiant_note in all_recevoir}
        form_noter_etudiant = ChoisirEtudiantForm(promo_cible=evaluation.get_ressource().get_promo_cible(), etudiants_a_retirer=etudiant_a_retirer)
        if form_noter_etudiant.validate_on_submit():
            print("hello?")
            etudiant = Etudiant.get_one(form_noter_etudiant.combo_box_etudiant.data)

            membres_groupe = [etudiant]

            form = BaremeForm(evaluation=evaluation)

            return render_template("grille_SAE_individuel.html",est_enseignant=isinstance(current_user, Enseignant), title="Noter les étudiants", subtitle="",
                                membres_groupe=membres_groupe, form=form, evaluation=evaluation, etudiant=etudiant, id_etudiant=etudiant.get_id_etudiant(),
                                note_critere=note_critere, ObtenirLivrable=ObtenirLivrable, ObtenirBonus=ObtenirBonus,
                                ObtenirTotal=ObtenirTotal, Recevoir=Recevoir)
        
        return redirect(url_for('noter_etudiant_menu_SAE_individuel', num_evaluation=num_evaluation))
    

@app.route("/professeur/noter-sae-groupe/<int:num_evaluation>/", defaults={'id_groupe':None}, methods=("POST","GET"))
@app.route("/professeur/noter-sae-groupe/<int:num_evaluation>/etudiant/<int:id_groupe>", methods=("POST","GET"))
@enseignant_required
def noter_grille_SAE_groupe(num_evaluation, id_groupe):
    evaluation = Evaluation.get_one(num_evaluation)
    all_groupe = session.query(Groupe).filter_by(num_evaluation=num_evaluation).all()
    groupe_a_retier =  {groupe.get_id_groupe() for groupe in all_groupe if groupe.get_note_groupe() is not None}
    form_noter_groupe = ChoisirGroupeForm(evaluation.get_num_evaluation(), groupe_a_retirer=groupe_a_retier)

    if form_noter_groupe.validate_on_submit() or id_groupe is not None:
        from EvalO.model.grille_note import GrilleNoteGroupe

        if id_groupe is not None:
            groupe = Groupe.get_one(id_groupe)
            note_critere = GrilleNoteGroupe(id_groupe, num_evaluation)
        else:
            groupe = Groupe.get_one(form_noter_groupe.combo_box_groupe.data)
            note_critere = GrilleNoteGroupe(form_noter_groupe.combo_box_groupe.data, num_evaluation)

        print(note_critere.get_grille_notes())
        print("le groupe choisi est :" + str(groupe.get_id_groupe()))

        appartenir = session.query(Appartenir).filter_by(id_groupe=groupe.get_id_groupe()).all()

        membres_groupe = []

        for app in appartenir:
            membre = Etudiant.get_one(app.get_id_etudiant())
            membres_groupe.append(membre)

        form = BaremeForm(evaluation=evaluation)

        return render_template("grille_SAE_groupe.html",est_enseignant=isinstance(current_user, Enseignant), title="Noter les groupes", subtitle="",
                            membre_du_groupe=membres_groupe, form=form, evaluation=evaluation, groupe=groupe, id_groupe=groupe.get_id_groupe(),
                            note_critere=note_critere, ObtenirCritere=ObtenirCritere ,ObtenirLivrable=ObtenirLivrable, ObtenirBonus=ObtenirBonus,
                            ObtenirTotal=ObtenirTotal, ObtenirLivrableGroupe=ObtenirLivrableGroupe,
                             ObtenirCritereGroupe=ObtenirCritereGroupe,
                              ObtenirBonusGroupe=ObtenirBonusGroupe, Recevoir=Recevoir, Remplir=Remplir)
    
    return redirect(url_for('noter_etudiants_menu_SAE_groupe', num_evaluation=num_evaluation))

@app.route("/professeur/noter-etudiant/menu/<int:num_evaluation>/")
def noter_etudiant_menu_SAE_individuel(num_evaluation):
    evaluation = Evaluation.get_one(num_evaluation)
    all_recevoir = session.query(Recevoir).filter_by(num_evaluation=num_evaluation).all()
    etudiant_a_retirer =  {etudiant_note.get_etudiant(etudiant_note.get_id_etudiant()) for etudiant_note in all_recevoir}
    form_noter_etudiant = ChoisirEtudiantForm(promo_cible=evaluation.get_ressource().get_promo_cible(), etudiants_a_retirer=etudiant_a_retirer)
    return render_template("noter_etudiant_menu_SAE_individuel.html",est_enseignant=isinstance(current_user, Enseignant), 
                           title="Noter les étudiants", subtitle="", form=form_noter_etudiant, evaluation=evaluation, etudiants_note=all_recevoir)


@app.route("/professeur/noter-groupe/menu/<int:num_evaluation>/")
@enseignant_required
def noter_etudiants_menu_SAE_groupe(num_evaluation):
    evaluation = Evaluation.get_one(num_evaluation)
    all_groupe = session.query(Groupe).filter_by(num_evaluation=num_evaluation).all()
    groupe_a_retier =  {groupe.get_id_groupe() for groupe in all_groupe if groupe.get_note_groupe() is not None}
    groupe_note = [groupe for groupe in all_groupe if groupe.get_note_groupe() is not None]
    form_noter_groupe = NoterGroupeForm(evaluation.get_num_evaluation(), groupe_a_retirer=groupe_a_retier)
    return render_template("noter_etudiants_menu_SAE_groupe.html", form=form_noter_groupe, groupe_note=groupe_note, evaluation=evaluation,est_enseignant=isinstance(current_user, Enseignant),  title="Noter les groupes", subtitle="")




@app.route("/noter-etudiant/ajouter/<int:num_evaluation>/", methods=("POST",))
@enseignant_required
def insert_note(num_evaluation):
    evaluation = Evaluation.get_one(num_evaluation)
    etudiants_note = session.query(Recevoir).filter_by(num_evaluation=num_evaluation).all()
    etudiant_a_retirer =  {etudiant_note.get_etudiant(etudiant_note.get_id_etudiant()) for etudiant_note in etudiants_note}
    form_noter_etudiant = NoterEtudiantForm(promo_cible=evaluation.get_ressource().get_promo_cible(), etudiants_a_retirer=etudiant_a_retirer)
    if form_noter_etudiant.validate_on_submit():
        if form_noter_etudiant.note.data < 0 or form_noter_etudiant.note.data > 20:
            flash("La note doit être comprise entre 0 et 20.", "warning")
        else:
            try:
                nouvelle_note = Recevoir(id_etudiant=form_noter_etudiant.combo_box_etudiant.data,
                                        num_evaluation=num_evaluation,
                                        note_finale=form_noter_etudiant.note.data)
                db.session.add(nouvelle_note)
                db.session.commit()
            except Exception as e:
                db.session.rollback()
                flash("Erreur lors de l'insertion de la note : " + str(e), "danger")
    elif form_noter_etudiant.is_submitted():
        flash("La note doit être comprise entre 0 et 20.", "warning")
    return redirect(url_for('noter_etudiant', num_evaluation=num_evaluation))


@app.route("/noter-etudiant/ajouter/groupe/<int:num_evaluation>/", methods=("POST",))
@enseignant_required()
def insert_note_groupe(num_evaluation):
    evaluation = Evaluation.get_one(num_evaluation)
    all_groupe = session.query(Groupe).filter_by(num_evaluation=num_evaluation).all()
    groupe_a_retier =  {groupe.get_id_groupe() for groupe in all_groupe if groupe.get_note_groupe() is not None}
    form_noter_groupe = NoterGroupeForm(evaluation.get_num_evaluation(), groupe_a_retirer=groupe_a_retier)
    if form_noter_groupe.validate_on_submit():
        if form_noter_groupe.note.data < 0 or form_noter_groupe.note.data > 20:
            flash("La note doit être comprise entre 0 et 20.", "warning")
        else:
            try:
                groupe = Groupe.get_one(form_noter_groupe.combo_box_groupe.data)
                groupe.set_note_groupe(form_noter_groupe.note.data)

                for membre in groupe.membres_du_groupe():
                    nouvelle_note = Recevoir(id_etudiant=membre.get_id_etudiant(),
                                            num_evaluation=num_evaluation,
                                            note_finale=form_noter_groupe.note.data)
                    db.session.add(nouvelle_note)
                db.session.commit()
            except Exception as e:
                db.session.rollback()
                flash("Erreur lors de l'insertion de la note : " + str(e), "danger")
    return redirect(url_for('noter_groupe', num_evaluation=num_evaluation))


@app.route("/noter-etudiant/supprimer/<int:num_evaluation>/etudiant/<int:id_etudiant>/", methods=("POST","GET"))
@enseignant_required()
def erase_note_simple(num_evaluation, id_etudiant):
    try:
        db.session.query(Recevoir).filter_by(num_evaluation=num_evaluation, id_etudiant=id_etudiant).delete()
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de la suppression de la note : " + str(e), "danger")
    return redirect(url_for('noter_etudiant', num_evaluation=num_evaluation))



@app.route("/noter-etudiant/supprimer-groupe/<int:num_evaluation>/groupe/<int:id_groupe>/", methods=("POST","GET"))
@enseignant_required
def erase_note_groupe(num_evaluation, id_groupe):
    try:
        groupe = Groupe.get_one(id_groupe)
        groupe.set_note_groupe(None)

        for membre in groupe.membres_du_groupe():
            recevoir = Recevoir.get_one(membre.get_id_etudiant(), num_evaluation)
            if recevoir:
                db.session.delete(recevoir)

        db.session.commit()
    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de la suppression de la note : " + str(e), "danger")
    return redirect(url_for('noter_groupe', num_evaluation=num_evaluation))



@app.route("/noter-etudiant/supprimer/<int:num_evaluation>/etudiant/<int:id_etudiant>/", methods=("POST","GET"))
@enseignant_required
def erase_note_SAE_individuel(num_evaluation, id_etudiant):
    try:
        db.session.query(Recevoir).filter_by(num_evaluation=num_evaluation, id_etudiant=id_etudiant).delete()

        db.session.query(ObtenirTotal).filter_by(num_evaluation=num_evaluation, id_etudiant=id_etudiant).delete()
        
        eval = Evaluation.get_one(num_evaluation)
        criteres = eval.get_relation_critere()
        livrables = eval.get_relation_livrables()
        bonuses = eval.get_relation_bonus()

        for critere in criteres:
            obtenir_critere = ObtenirCritere.get_one(id_etudiant, num_evaluation, critere.get_id_critere())
            if obtenir_critere:
                db.session.delete(obtenir_critere)
        
        for livrable in livrables:
            obtenir_livrable = ObtenirLivrable.get_one(id_etudiant, livrable.get_id_livrable())
            if obtenir_livrable:
                db.session.delete(obtenir_livrable)

        for bonus in bonuses:
            obtenir_bonus = ObtenirBonus.get_one(id_etudiant, bonus.get_id_bonus())
            if obtenir_bonus:
                db.session.delete(obtenir_bonus)

        db.session.commit()
    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de la suppression de la note : " + str(e), "danger")
    return redirect(url_for('noter_etudiant_menu_SAE_individuel', num_evaluation=num_evaluation))

@app.route("/noter-etudiant/supprimer-SAE-groupe/<int:num_evaluation>/groupe/<int:id_groupe>/", methods=("POST","GET"))
def erase_note_SAE_groupe(num_evaluation, id_groupe):

    groupe = Groupe.get_one(id_groupe)

    try:

        db.session.query(Groupe).filter_by(id_groupe=id_groupe).update({Groupe.note_groupe: None})
        db.session.query(ObtenirCritereGroupe).filter_by(num_evaluation=num_evaluation, id_groupe=id_groupe).delete()
        db.session.query(ObtenirLivrableGroupe).filter_by(id_groupe=id_groupe).delete()
        db.session.query(ObtenirBonusGroupe).filter_by(id_groupe=id_groupe).delete()

        db.session.commit()

        for membre in groupe.get_relation_appartenir():

            db.session.query(Recevoir).filter_by(num_evaluation=num_evaluation, id_etudiant=membre.get_id_etudiant()).delete()

            db.session.query(ObtenirTotal).filter_by(num_evaluation=num_evaluation, id_etudiant=membre.get_id_etudiant()).delete()
            
            eval = Evaluation.get_one(num_evaluation)
            criteres = eval.get_relation_critere()
            livrables = eval.get_relation_livrables()
            bonuses = eval.get_relation_bonus()

            for critere in criteres:
                obtenir_critere = ObtenirCritere.get_one(membre.get_id_etudiant(), num_evaluation, critere.get_id_critere())
                if obtenir_critere:
                    db.session.delete(obtenir_critere)
            
            for livrable in livrables:
                obtenir_livrable = ObtenirLivrable.get_one(membre.get_id_etudiant(), livrable.get_id_livrable())
                if obtenir_livrable:
                    db.session.delete(obtenir_livrable)

            for bonus in bonuses:
                obtenir_bonus = ObtenirBonus.get_one(membre.get_id_etudiant(), bonus.get_id_bonus())
                if obtenir_bonus:
                    db.session.delete(obtenir_bonus)

            db.session.commit()

        flash('Note supprimée avec succès.', 'success')
    
    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de la suppression de la note : " + str(e), "danger")
        print(str(e))

    return redirect(url_for('noter_etudiants_menu_SAE_groupe', num_evaluation=num_evaluation))

    

@app.route("/feedback/<int:num_evaluation>/etudiant/<int:id_etudiant>/")
@enseignant_required
def feedback(num_evaluation, id_etudiant):
    evaluation = Evaluation.get_one(num_evaluation)
    etudiant = Etudiant.get_one(id_etudiant)
    recevoir = session.query(Recevoir).filter_by(num_evaluation=num_evaluation, id_etudiant=id_etudiant).first()
    if recevoir.feedback is not None:
        form_feedback = FeedbackForm(feedback=recevoir.get_feedback())
    else:
        form_feedback = FeedbackForm()
    return render_template("feedback.html", form=form_feedback, evaluation=evaluation, etudiant=etudiant,est_enseignant=isinstance(current_user, Enseignant), title="Donner un feedback", subtitle="")

@app.route("/feedback/submit/<int:num_evaluation>/etudiant/<int:id_etudiant>/", methods=("POST",))
@enseignant_required
def submit_feedback(num_evaluation, id_etudiant):
    form_feedback = FeedbackForm()
    if form_feedback.validate_on_submit():
        try:
            recevoir = session.query(Recevoir).filter_by(num_evaluation=num_evaluation, id_etudiant=id_etudiant).first()
            recevoir.set_feedback(form_feedback.feedback.data)

            db.session.commit()
            flash("Feedback enregistré avec succès.", "success")
        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de l'enregistrement du feedback : " + str(e), "danger")
    return redirect(url_for('noter_etudiant', num_evaluation=num_evaluation))

@app.route("/auto-eval/<int:id_etudiant>/<string:vue_associee>/<int:num_evaluation>", methods=["GET"])
@etudiant_required()
def auto_eval(id_etudiant, num_evaluation, vue_associee):
    form = AutoEvalForm()
    etudiant=Etudiant.get_one(id_etudiant)
    evaluation=Evaluation.get_one(num_evaluation)

    return render_template("auto_eval.html", title="Auto Evaluation",est_etudiant=isinstance(current_user, Etudiant), form=form, evaluation=evaluation, etudiant=etudiant, vue_associee=vue_associee)

@app.route("/auto-eval/<int:id_etudiant>/evaluations/<int:num_evaluation>", methods=["POST"])
@etudiant_required()
def inserer_auto_eval(id_etudiant, num_evaluation):
    form = AutoEvalForm()
    if form.note.data < 0 or form.note.data > 20:
        flash("La note doit être comprise entre 0 et 20.", "warning")
        return redirect(url_for("auto_eval", id_etudiant=id_etudiant, num_evaluation=num_evaluation, vue_associee="inserer_auto_eval"))
    if form.validate_on_submit():
        try:
            auto_eval = ObtenirTotal.get_one(id_etudiant, num_evaluation)
            if auto_eval:
                auto_eval.note_auto_eval = form.note.data
            else:
                auto_eval = ObtenirTotal(id_etudiant=id_etudiant,
                                            id_evaluation=num_evaluation,
                                            note_auto_eval=form.note.data)
                db.session.add(auto_eval)
            db.session.commit()
            flash(f"Votre note pour l'auto-eval est {form.note.data}/20", "success")
        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de l'envoi de l'auto-évaluation : " + str(e), "danger")
    return redirect(url_for("inserer_auto_eval", id_etudiant=id_etudiant, num_evaluation = num_evaluation))


@app.route("/professeur/")
@enseignant_required()
def main_professeur():
    return render_template("gerer_evaluations.html",est_enseignant=isinstance(current_user, Enseignant), professeur="Cricri", title="Gérer les évaluations", subtitle="")


@app.route("/professeur/noter-evaluation/<int:promo_cible>/")
@enseignant_required()
def noter_evaluation_menu(promo_cible):
    les_ressources = Ressource.all()
    return render_template("noter_evaluation_menu.html", ressources=les_ressources, est_enseignant=isinstance(current_user, Enseignant), title="Noter une évaluation", subtitle="Choisir une evaluation", promo_cible=promo_cible)


@app.route("/professeur/rechercher-evaluation/<int:promo_cible>/")
@enseignant_required()
def rechercher_evaluation(promo_cible):
    les_ressources = Ressource.all()
    return render_template("rechercher_evaluation_menu.html", ressources=les_ressources, est_enseignant=isinstance(current_user, Enseignant), title="gérer les évaluations", subtitle="rechercher une evaluation", promo_cible=promo_cible)

@app.route("/professeur/evaluation/creer/")
@enseignant_required()
def creer_evaluation():
    prof = Enseignant.get_one(1)
    return render_template("creer_evaluation.html", professeur=prof, est_enseignant=isinstance(current_user, Enseignant), title="Gérer les Evaluations", subtitle="Créer une évaluation")
