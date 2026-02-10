from EvalO.app import app, session, db
from EvalO.model import *
from EvalO.forms import *

from flask import render_template, redirect, url_for, flash

from flask_login import current_user
from datetime import datetime
from EvalO.model.authentification import enseignant_required

@app.route("/professeur/update-evaluation/<int:id_evaluation>/promo/<int:promo_cible>/")
@enseignant_required()
def update_evaluation(promo_cible, id_evaluation):
    eval = Evaluation.get_one(id_evaluation)
    form = CreerEvaluationForm(promo_cible, nom_evaluation=eval.get_nom_evaluation(),
                               coef_evaluation=eval.get_coef(),
                               combo_box_ressource=eval.get_ressource().get_nom_ressource())
    return render_template("enseignant/evaluations/update_eval_simple.html",
                           est_enseignant=isinstance(current_user, Enseignant), title="Gérer les évaluations",
                           subtitle="Créer une évaluation simple", form=form, promo_cible=promo_cible,
                           id_evaluation=id_evaluation)


@app.route("/update-evaluation/<int:id_evaluation>/promo/<int:promo_cible>/", methods=("POST",))
@enseignant_required()
def save_eval_simple(id_evaluation, promo_cible):
    evaluation = Evaluation.get_one(id_evaluation)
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
    return render_template("enseignant/evaluations/update_eval_simple.html",
                           est_enseignant=isinstance(current_user, Enseignant), title="Gérer les évaluations",
                           subtitle="Mettre à jour une évaluation simple", form=form, promo_cible=promo_cible,
                           id_evaluation=id_evaluation)


@app.route("/delete-evaluation/<int:id_evaluation>/promo/<int:promo_cible>/")
@enseignant_required()
def delete_evaluation(id_evaluation, promo_cible):
    les_ressources = Ressource.all()
    eval = Evaluation.get_one(id_evaluation)
    return render_template("enseignant/evaluations/popup/pop_up_supprimer_eval_simple.html",
                           est_enseignant=isinstance(current_user, Enseignant), title="Gérer les évaluations",
                           ressources=les_ressources, subtitle="Rechercher une évaluation", promo_cible=promo_cible,
                           eval=eval)
    evaluation = Evaluation.get_one(id_evaluation)
    return render_template("pop_up_supprimer_eval_simple.html", title="Gérer les évaluations",
                           ressources=les_ressources, subtitle="Rechercher une évaluation", promo_cible=promo_cible,
                           eval=evaluation)


@app.route("/erase-evaluation/<int:id_evaluation>/promo/<int:promo_cible>/", methods=("POST", "GET"))
@enseignant_required()
def erase_evaluation(id_evaluation, promo_cible):
    evaluation = session.query(Evaluation).filter_by(num_evaluation=id_evaluation).first()
    try:
        db.session.query(ObtenirCritereGroupe).filter_by(num_evaluation=id_evaluation).delete()
        db.session.query(ObtenirCritere).filter_by(num_evaluation=id_evaluation).delete()
        if Bonus.get_one(id_evaluation):
            id_bonus = Bonus.get_one(id_evaluation).get_id_bonus()
            db.session.query(ObtenirBonusGroupe).filter_by(id_bonus=id_bonus).delete()
            db.session.query(ObtenirBonus).filter_by(id_bonus=id_bonus).delete()
        db.session.query(Bonus).filter_by(num_evaluation=id_evaluation).delete()
        if Livrable.get_one(id_evaluation):
            id_livrable = Livrable.get_one(id_evaluation).get_id_livrable()
            db.session.query(ObtenirLivrableGroupe).filter_by(id_livrable=id_livrable).delete()
            db.session.query(ObtenirLivrable).filter_by(id_livrable=id_livrable).delete()
        db.session.query(ObtenirTotal).filter_by(num_evaluation=id_evaluation).delete()
        db.session.query(Remplir).filter_by(num_evaluation=id_evaluation).delete()
        db.session.query(Recevoir).filter_by(num_evaluation=id_evaluation).delete()
        db.session.query(Critere).filter_by(num_evaluation=id_evaluation).delete()
        db.session.query(Bonus).filter_by(num_evaluation=id_evaluation).delete()
        db.session.query(Livrable).filter_by(num_evaluation=id_evaluation).delete()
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
    return render_template("enseignant/evaluations/creer_eval_simple.html",
                           est_enseignant=isinstance(current_user, Enseignant), title="Gérer les évaluations",
                           subtitle="Créer une évaluation simple", form=form, promo_cible=promo_cible)


@app.route('/creer-evaluation/<int:promo_cible>', methods=("POST",))
@enseignant_required()
def insert_eval_simple(promo_cible):
    un_form = CreerEvaluationForm(promo_cible)
    if un_form.validate_on_submit():
        try:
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
    return render_template("enseignant/evaluations/creer_eval_simple.html",
                           est_enseignant=isinstance(current_user, Enseignant), title="Gérer les évaluations",
                           subtitle="Créer une évaluation simple", form=un_form, promo_cible=promo_cible)

@app.route("/professeur/rechercher-evaluation/<int:promo_cible>/")
@enseignant_required()
def rechercher_evaluation(promo_cible):
    les_ressources = Ressource.all()
    return render_template("enseignant/evaluations/rechercher_evaluation_menu.html", ressources=les_ressources, est_enseignant=isinstance(current_user, Enseignant), title="gérer les évaluations", subtitle="rechercher une evaluation", promo_cible=promo_cible)

@app.route("/professeur/evaluation/creer/")
@enseignant_required()
def creer_evaluation():
    prof = Enseignant.get_one(1)
    return render_template("enseignant/evaluations/creer_evaluation.html", professeur=prof, est_enseignant=isinstance(current_user, Enseignant), title="Gérer les Evaluations", subtitle="Créer une évaluation")