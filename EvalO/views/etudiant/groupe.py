from EvalO.app import app, session, db
from EvalO.model import *
from EvalO.forms import *

from flask import render_template, redirect, request, url_for, flash

from flask_login import current_user
from EvalO.model.authentification import etudiant_required

@app.route("/etudiant/<int:id_etudiant>/rejoindre-un-groupe/<int:num_evaluation>", methods=["POST", "GET"])
@etudiant_required()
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
            if ancien_groupe:
                nb_membres = db.session.query(Appartenir).filter_by(id_groupe=ancien_groupe.id_groupe).count()
                if nb_membres == 0:
                    ancien_groupe.delete()
                else:
                    prenom_etudiant = (etudiant.get_prenom_etudiant() or "").strip()
                    if prenom_etudiant:
                        morceaux = [m.strip() for m in (ancien_groupe.get_nom_groupe() or "").split(",") if m.strip()]
                        morceaux = [m for m in morceaux if m.lower() != prenom_etudiant.lower()]
                        ancien_groupe.nom_groupe = ", ".join(morceaux)[:30]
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
                relation_appartenir = Appartenir(id_etudiant=id_etudiant, id_groupe=groupe.get_id_groupe())
                relation_appartenir.add()
                prenom_etudiant = etudiant.get_prenom_etudiant()
                nom_groupe_actuel = groupe.get_nom_groupe() or ""
                if prenom_etudiant and prenom_etudiant.lower() not in nom_groupe_actuel.lower():
                    separateur = ", " if nom_groupe_actuel else ""
                    nouveau_nom = f"{nom_groupe_actuel}{separateur}{prenom_etudiant}"
                    groupe.nom_groupe = nouveau_nom
                db.session.commit()
                flash("Vous avez rejoint le groupe avec succès !", "success")
            except Exception as e:
                db.session.rollback()
                flash("Erreur lors de l'insertion du groupe : " + str(e), "danger")
        return redirect(url_for("rejoindre_groupe", id_etudiant=id_etudiant, num_evaluation=num_evaluation))
    next_url = request.args.get("next")
    return render_template("etudiant/evaluations/rejoindre_un_groupe.html",
                           etudiant=etudiant,
                           form=form_rejoindre_un_groupe,
                           id_etudiant=id_etudiant,
                           num_evaluation=num_evaluation,
                           next_url=next_url,
                           est_etudiant=isinstance(current_user, Etudiant),
                           title="Rejoindre un groupe", subtitle="")

@app.route("/etudiant/<int:id_etudiant>/cree-groupe/<int:num_evaluation>", methods=["POST","GET"])
@etudiant_required()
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

@app.route("/etudiant/<int:id_etudiant>/eraser-groupe/<int:num_evaluation>", methods=["POST"])
@etudiant_required()
def eraser_groupe(id_etudiant, num_evaluation):
    etudiant = Etudiant.get_one(id_etudiant)
    relation_appartenir = db.session.query(Appartenir).join(Groupe).filter(Appartenir.id_etudiant == id_etudiant).filter(Groupe.num_evaluation == num_evaluation).first()

    if relation_appartenir is None:
        flash("Vous n'appartenez à aucun groupe pour cette évaluation.", "warning")
        return redirect(url_for("rejoindre_groupe", id_etudiant=id_etudiant, num_evaluation=num_evaluation))

    groupe = relation_appartenir.get_relation_groupe()
    relation_appartenir.delete()
    db.session.flush()
    nb_membres = db.session.query(Appartenir).filter_by(id_groupe=groupe.id_groupe).count()
    if nb_membres == 0:
        groupe.delete()
    else:
        prenom_etudiant = (etudiant.get_prenom_etudiant() or "").strip()
        if prenom_etudiant:
            nouveau_nom = [m.strip() for m in (groupe.get_nom_groupe() or "").split(",") if m.strip()]
            nouveau_nom = [m for m in nouveau_nom if m.lower() != prenom_etudiant.lower()]
            groupe.nom_groupe = ", ".join(nouveau_nom)
    
    db.session.commit()
    return redirect(url_for("rejoindre_groupe", id_etudiant=id_etudiant, num_evaluation=num_evaluation,est_etudiant=isinstance(current_user, Etudiant)))