from EvalO.app import app, session, db, cache
from EvalO.model import *
from EvalO.forms import *

from flask import render_template, redirect, url_for, flash

from flask_login import current_user
from sqlalchemy.orm import joinedload
from datetime import datetime
from EvalO.model.authentification import enseignant_required

@app.route("/professeur/creer-sae/<int:promo_cible>", defaults={'key_evaluation': None})
@app.route("/professeur/creer-sae/<int:promo_cible>/<string:key_evaluation>")
@enseignant_required()
def creer_sae_menu(promo_cible, key_evaluation):
    if key_evaluation is None:
        evaluation = Evaluation(nom_evaluation="", description_evaluation="",
                              date_creation=datetime.now().date(),
                              coef_evaluation=1, git_demande=False, id_ressource=0)
        key_evaluation = 'new_sae'
        cache.set(key_evaluation, evaluation, timeout=3000)
        return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))
    else:
        evaluation = cache.get(key_evaluation)
    if not evaluation:
        flash("Erreur: évaluation non trouvée dans le cache.", "danger")
        return redirect(url_for('creer_sae_menu', promo_cible=promo_cible))
    sae_is_new = Evaluation.sae_is_new()
    checkbox_git_demande = 'O' if evaluation.get_git_demande() else 'N'
    form_creer_sae = CreerSaeForm(
        promo_cible, 
        nom_sae=evaluation.get_nom_evaluation(),
        coef_sae=evaluation.get_coef(),
        combo_box_ressource=evaluation.get_ressource().id_ressource if evaluation.get_ressource() else None,
        description=evaluation.get_description(),
        checkbox_demander_git=checkbox_git_demande
    )
    en_groupe = evaluation.get_ressource().ressource_est_en_groupe() if evaluation.get_ressource() else False
    form_ajouter_critere = AjouterCritereForm(engroupe=en_groupe)
    form_ajouter_livrable = AjouterLivrableForm(engroupe=en_groupe)
    form_ajouter_bonus = AjouterBonusForm(engroupe=en_groupe)
    tous_les_acs = Apprentissage.liste_acs_avec_competence()
    return render_template("enseignant/evaluations/creer_sae.html",
                         title="Gérer les évaluations",
                         subtitle="Créer une SAE",
                         form_creer_sae=form_creer_sae,
                         form_ajouter_critere=form_ajouter_critere,
                         form_ajouter_livrable=form_ajouter_livrable,
                         form_ajouter_bonus=form_ajouter_bonus,
                         promo_cible=promo_cible,
                         key_evaluation=key_evaluation,
                         evaluation=evaluation,
                         sae_is_new=sae_is_new,
                         tous_les_acs=tous_les_acs,
                         est_enseignant=isinstance(current_user, Enseignant))

@app.route("/professeur/creer-sae/redirect/retour/<int:promo_cible>")
@enseignant_required()
def retour_creer_sae(promo_cible):
    if Evaluation.sae_is_new():
        return redirect(url_for('main_professeur'))
    else:
        cache.delete('new_sae')
        return redirect(url_for('rechercher_evaluation', promo_cible=promo_cible))


@app.route("/professeur/creer-sae/put_in_cache/<int:promo_cible>/eval/<int:num_evaluation>")
@enseignant_required()
def put_in_cache_sae(promo_cible, num_evaluation):
    evaluation = db.session.query(Evaluation).options(
        joinedload(Evaluation.relation_critere),
        joinedload(Evaluation.relation_livrables),
        joinedload(Evaluation.relation_bonus),
    ).filter_by(num_evaluation=num_evaluation).first()
    if not evaluation:
        flash("Évaluation introuvable.", "danger")
        return redirect(url_for('rechercher_evaluation', promo_cible=promo_cible))
    key_evaluation = evaluation.set_key_eval_in_cache()
    return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))


@app.route("/professeur/creer-sae/modif-info/<int:promo_cible>/<string:key_evaluation>", methods=["POST",])
@enseignant_required()
def modif_info_sae(promo_cible, key_evaluation):
    evaluation = cache.get(key_evaluation)
    form_creer_sae = CreerSaeForm(promo_cible)
    if form_creer_sae.validate_on_submit():
        evaluations = session.query(Evaluation.nom_evaluation).all()
        if evaluation.get_nom_evaluation() in evaluations:
            flash("Le nom de l'évaluation existe déjà. Veuillez en choisir un autre.", "danger")
            return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))
        evaluation.set_nom_evaluation(form_creer_sae.get_nom_sae())
        evaluation.set_coef(form_creer_sae.get_coef_sae())
        evaluation.set_id_ressource(form_creer_sae.get_combo_box_ressource())
        evaluation.set_description(form_creer_sae.get_description())
        evaluation.set_git_demande(form_creer_sae.get_checkbox_demander_git() == 'O')
        cache.set(key_evaluation, evaluation, timeout=3000)
        session.commit()
        flash("Informations mises à jour avec succès.", "success")
    return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))

@app.route("/professeur/creer-sae/ajouter-critere/<int:promo_cible>/<string:key_evaluation>", methods=["POST",])
@enseignant_required()
def ajouter_critere_sae(promo_cible, key_evaluation):
    evaluation = cache.get(key_evaluation)
    if not evaluation:
        flash("Erreur: évaluation non trouvée dans le cache.", "danger")
        return redirect(url_for('creer_sae_menu', promo_cible=promo_cible)) 
    en_groupe = evaluation.get_ressource().ressource_est_en_groupe() if evaluation.get_ressource() else False
    form_ajouter_critere = AjouterCritereForm(engroupe=en_groupe)
    if form_ajouter_critere.validate_on_submit():

        en_groupe = form_ajouter_critere.get_mode_eval()

        if form_ajouter_critere.get_nbr_points_critere() <= 0 or form_ajouter_critere.get_nbr_points_critere() >= 1000:
            flash("Le barème du critere doit être supérieur à 0 et inferieur à 1000.", "danger")
            return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))

        critere = Critere(id_critere=Critere.get_available_id(), num_evaluation=evaluation.get_num_evaluation(),
                          nom_critere=form_ajouter_critere.get_nom_critere(),
                          bareme_critere=form_ajouter_critere.get_nbr_points_critere(),
                          mode_evaluation=en_groupe,
                          num_apprentissage=form_ajouter_critere.get_acs_associe())

        evaluation.get_relation_critere().append(critere)
        cache.set(key_evaluation, evaluation, timeout=3000)
        flash(f"Critère {critere.get_nom_critere()} ajouté avec succès.", "success")
    else:
        for field, errors in form_ajouter_critere.errors.items():
            for error in errors:
                flash(f"Erreur dans le champ {field}: {error}", "danger")
    return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))


@app.route("/professeur/creer-sae/supprimer-cirtere/<int:promo_cible>/<string:key_evaluation>/<int:id_critere>")
@enseignant_required()
def supprimer_critere_sae(key_evaluation, promo_cible, id_critere):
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


@app.route("/professeur/creer-sae/ajouter-livrable/<int:promo_cible>/<string:key_evaluation>", methods=["POST",])
@enseignant_required()
def ajouter_livrable_sae(promo_cible, key_evaluation):
    evaluation = cache.get(key_evaluation)
    en_groupe = evaluation.get_ressource().ressource_est_en_groupe() if evaluation.get_ressource() else False
    form_ajouter_livrable = AjouterLivrableForm(engroupe=en_groupe)
    if form_ajouter_livrable.validate_on_submit():
        en_groupe = form_ajouter_livrable.get_mode_eval()
        if form_ajouter_livrable.get_nbr_points_livrable() <= 0 or form_ajouter_livrable.get_nbr_points_livrable() >= 1000:
            flash("Le barème du livrable doit être supérieur à 0 et inferieur à 1000.", "danger")
            return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))
        livrable = Livrable(id_livrable=Livrable.get_available_id(), num_evaluation=evaluation.get_num_evaluation(),
                            description_livrable=form_ajouter_livrable.get_nom_livrable(),
                            bareme_livrable=form_ajouter_livrable.get_nbr_points_livrable(),
                            mode_evaluation=en_groupe)

        evaluation.get_relation_livrables().append(livrable)
        cache.set(key_evaluation, evaluation, timeout=3000)
        flash(f"Un nouveau livrable a été ajouté avec succès.", "success")
    return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))


@app.route("/professeur/creer-sae/supprimer-livrable/<int:promo_cible>/<string:key_evaluation>/<int:id_livrable>")
@enseignant_required()
def supprimer_livrable_sae(key_evaluation, promo_cible, id_livrable):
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


@app.route("/professeur/creer-sae/ajouter-bonus/<int:promo_cible>/<string:key_evaluation>", methods=["POST",])
@enseignant_required()
def ajouter_bonus_sae(promo_cible, key_evaluation):
    evaluation = cache.get(key_evaluation)
    en_groupe = evaluation.get_ressource().ressource_est_en_groupe() if evaluation.get_ressource() else False
    form_ajouter_bonus = AjouterBonusForm(engroupe=en_groupe)
    if form_ajouter_bonus.validate_on_submit():
        en_groupe = form_ajouter_bonus.get_mode_eval()
        if form_ajouter_bonus.get_nbr_points_bonus() <= 0 or form_ajouter_bonus.get_nbr_points_bonus() >= 1000:
            flash("Le barème du bonus doit être supérieur à 0 et inferieur à 1000.", "danger")
            return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))
        bonus = Bonus(id_bonus=Bonus.get_available_id(), num_evaluation=evaluation.get_num_evaluation(),
                      description_bonus=form_ajouter_bonus.get_nom_bonus(),
                      bareme_bonus=form_ajouter_bonus.get_nbr_points_bonus(),
                      mode_evaluation=en_groupe)

        evaluation.get_relation_bonus().append(bonus)
        cache.set(key_evaluation, evaluation, timeout=3000)
        flash(f"Un nouveau bonus a été ajouté avec succès.", "success")
    return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))


@app.route("/professeur/creer-sae/supprimer-bonus/<int:promo_cible>/<string:key_evaluation>/<int:id_bonus>")
@enseignant_required()
def supprimer_bonus_sae(key_evaluation, promo_cible, id_bonus):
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


@app.route("/professeur/creer-sae/ajouter-sae/<int:promo_cible>/<string:key_evaluation>", methods=["POST", "GET"])
@enseignant_required()
def inserer_sae(promo_cible, key_evaluation):
    cached_evaluation = cache.get(key_evaluation)
    if cached_evaluation.get_nom_evaluation() == "":
        flash("Le nom de la SAE ne peut pas être vide.", "danger")
        return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))

    if cached_evaluation.get_relation_critere() == [] and cached_evaluation.get_relation_livrables() == [] and cached_evaluation.get_relation_bonus() == []:
        flash("Une SAE doit contenir au moins un critère ou un livrable ou bonus.", "danger")
        return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))

    num_evaluations = [evaluation.get_num_evaluation() for evaluation in session.query(Evaluation).all()]

    if cached_evaluation.get_num_evaluation() in num_evaluations:
        try:

            from sqlalchemy import delete

            print("bonjour")

            existing_eval = session.query(Evaluation).filter_by(
                num_evaluation=cached_evaluation.get_num_evaluation()
            ).first()

            session.commit()

            existing_eval.set_nom_evaluation(cached_evaluation.get_nom_evaluation())
            existing_eval.set_description(cached_evaluation.get_description())
            existing_eval.set_coef(cached_evaluation.get_coef())
            existing_eval.set_id_ressource(cached_evaluation.get_id_ressource())
            existing_eval.set_git_demande(cached_evaluation.get_git_demande())

            set_critere_old = set(existing_eval.get_relation_critere())
            set_critere_new = set(cached_evaluation.get_relation_critere())

            print(set_critere_old - set_critere_new)


            for critere_to_delete in set_critere_old - set_critere_new:

                print(critere_to_delete.get_relation_obtenir_critere_etudiant())

                # Supression moderne avec SQLAlchemy 2.0
                # par se que ça marche pour je ne sait quelle raison avec celui là
                db.session.execute(
                    delete(ObtenirCritere).where(
                        (ObtenirCritere.id_critere == critere_to_delete.id_critere)&
                        (ObtenirCritere.num_evaluation == critere_to_delete.num_evaluation)
                    )
                )

                db.session.execute(
                    delete(ObtenirCritereGroupe).where(
                        (ObtenirCritereGroupe.id_critere == critere_to_delete.id_critere) &
                        (ObtenirCritereGroupe.num_evaluation == critere_to_delete.num_evaluation)
                    )
                )

                db.session.commit()

                print(critere_to_delete.get_relation_obtenir_critere_etudiant())

            for critere_to_delete in set_critere_old - set_critere_new:
                db.session.delete(critere_to_delete)
                db.session.flush()

            print("là")

            for critere in set_critere_new - set_critere_old:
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

            set_livrable_old = set(existing_eval.get_relation_livrables())
            set_livrable_new = set(cached_evaluation.get_relation_livrables())

            for livrable_to_delete in set_livrable_old - set_livrable_new:
                db.session.execute(
                    delete(ObtenirLivrable).where(
                        ObtenirLivrable.id_livrable == livrable_to_delete.id_livrable
                    )
                )

                db.session.execute(
                    delete(ObtenirLivrableGroupe).where(
                        ObtenirLivrableGroupe.id_livrable == livrable_to_delete.id_livrable
                    )
                )

                db.session.commit()

                db.session.delete(livrable_to_delete)
                db.session.flush()

            for livrable in set_livrable_new - set_livrable_old:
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

            set_bonus_old = set(existing_eval.get_relation_bonus())
            set_bonus_new = set(cached_evaluation.get_relation_bonus())

            for bonus_to_delete in set_bonus_old - set_bonus_new:

                db.session.execute(
                    delete(ObtenirBonus).where(
                        ObtenirBonus.id_bonus == bonus_to_delete.id_bonus
                    )
                )

                db.session.execute(
                    delete(ObtenirBonusGroupe).where(
                        ObtenirBonusGroupe.id_bonus == bonus_to_delete.id_bonus
                    )
                )

                db.session.commit()
                db.session.delete(bonus_to_delete)
                db.session.flush()

            for bonus in set_bonus_new - set_bonus_old:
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

            session.flush()

            new_evaluation = Evaluation.get_one(existing_eval.get_num_evaluation())

            # if not new_evaluation.get_ressource().ressource_est_en_groupe():
            #     new_evaluation.update_note_inidviduel()
            # else:
            #     new_evaluation.update_note_groupe()

            if not new_evaluation.get_ressource().ressource_est_en_groupe():
                new_evaluation.update_note_inidviduel()
            else:
                new_evaluation.update_note_groupe()

            flash("modifiction effective.", "success")
        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de la mise à jour de la SAE : " + str(e), "danger")
            return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))
        cache.delete(key_evaluation)
        return redirect(url_for('rechercher_evaluation', promo_cible=promo_cible))
    else:
        try:
            db.session.add(cached_evaluation)
            db.session.commit()
            flash("nouvelle Sae " + cached_evaluation.get_nom_evaluation() + " créer", "success")
        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de l'insertion de la SAE : " + str(e), "danger")
            return redirect(url_for('creer_sae_menu', promo_cible=promo_cible, key_evaluation=key_evaluation))
        cache.delete(key_evaluation)
        return redirect(url_for('main_professeur'))