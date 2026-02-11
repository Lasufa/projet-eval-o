from EvalO.app import app, session, db
from EvalO.forms import *

from flask import render_template, redirect, url_for, flash

from flask_login import current_user
from EvalO.model.authentification import enseignant_required

@app.route("/professeur/acs", methods=["GET"])
@enseignant_required()
def gerer_acs():
    apprentissages = Apprentissage.all()
    return render_template("enseignant/evaluations/acs/gerer_acs.html",
                           est_enseignant=isinstance(current_user, Enseignant),
                           title="Gérer les apprentissages critiques", subtitle="", apprentissages=apprentissages)


@app.route('/professeur/acs/nouveau', methods=["GET"])
@enseignant_required()
def creer_acs():
    form_creer_acs = CreerACSForm()
    return render_template("enseignant/evaluations/acs/creer_acs.html",
                           est_enseignant=isinstance(current_user, Enseignant), title="Gérer les évaluations",
                           subtitle="Créer une ACS", form_creer_acs=form_creer_acs)


@app.route('/professeur/acs/<string:num_apprentissage>/edition')
@enseignant_required()
def modif_acs(num_apprentissage):
    apprentissage = session.query(Apprentissage).filter_by(num_apprentissage=num_apprentissage).first()
    form_creer_acs = CreerACSForm(
        nom_acs=apprentissage.get_num_apprentissage(),
        description_acs=apprentissage.get_description_apprentissage(),
        combo_box_competences=apprentissage.get_num_competence()
    )
    return render_template("enseignant/evaluations/acs/update_acs.html", title="Gérer les évaluations",
                           subtitle="Créer une ACS", est_enseignant=isinstance(current_user, Enseignant),
                           form_creer_acs=form_creer_acs, num_apprentissage=apprentissage.num_apprentissage)


@app.route('/professeur/acs/<string:num_apprentissage>/edition', methods=["POST",])
@enseignant_required()
def update_acs(num_apprentissage):
    apprentissage = Apprentissage.get_one(num_apprentissage)
    form_creer_acs = CreerACSForm(
        nom_acs=apprentissage.get_num_apprentissage(),
        description_acs=apprentissage.get_description_apprentissage(),
        combo_box_competences=apprentissage.get_num_competence()
    )
    if form_creer_acs.validate_on_submit():
        try:
            apprentissage.set_description_apprentissage(form_creer_acs.description_acs.data)
            apprentissage.set_num_competence(form_creer_acs.combo_box_competences.data)
            db.session.commit()
            flash("Opération réussie.", "success")
        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de la mise à jour de l'ACS : " + str(e), "danger")
            return redirect(url_for('gerer_acs'))
    return render_template("enseignant/evaluations/acs/update_acs.html",
                           est_enseignant=isinstance(current_user, Enseignant), title="Gérer les évaluations",
                           subtitle="Mettre à jour une ACS", form_creer_acs=form_creer_acs,
                           num_apprentissage=num_apprentissage)


@app.route('/professeur/acs/<string:num_apprentissage>/suppression', methods=["GET"])
@enseignant_required()
def pop_up_supprimer_acs(num_apprentissage):
    apprentissage = Apprentissage.get_one(num_apprentissage)
    return render_template("enseignant/evaluations/popup/pop_up_supprimer_acs.html",
                           est_enseignant=isinstance(current_user, Enseignant),
                           title="Gérer les apprentissages critiques", subtitle="", apprentissage=apprentissage)


@app.route('/professeur/acs/<string:num_apprentissage>/suppression/confirmation', methods=["POST", "GET"])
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


@app.route('/professeur/acs', methods=["POST",])
@enseignant_required()
def insert_acs():
    form_creer_acs = CreerACSForm()
    if form_creer_acs.validate_on_submit():
        try:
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
                flash(f"Opération réussie., apprentissage {inserted_acs.get_num_apprentissage()} créer avec sucess",
                      "success")

        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de l'insertion de l'ACS : " + str(e), "danger")
        return redirect(url_for('gerer_acs'))
    return render_template("enseignant/evaluations/acs/creer_acs.html",
                           est_enseignant=isinstance(current_user, Enseignant), title="Gérer les évaluations",
                           subtitle="Créer une ACS", form_creer_acs=form_creer_acs)