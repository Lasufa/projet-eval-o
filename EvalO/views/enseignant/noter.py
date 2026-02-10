from EvalO.app import app, session, db
from EvalO.model import *
from EvalO.forms import *

from flask import render_template, request, redirect, url_for, flash, jsonify

from flask_login import current_user
from EvalO.model.authentification import enseignant_required

@app.route("/professeur/noter-etudiant/<int:id_evaluation>/")
@enseignant_required()
def noter_etudiant(id_evaluation):
    evaluation = Evaluation.get_one(id_evaluation)
    all_recevoir = session.query(Recevoir).filter_by(num_evaluation=id_evaluation).all()
    etudiant_a_retirer = {etudiant_note.get_etudiant(etudiant_note.get_id_etudiant()) for etudiant_note in all_recevoir}
    form_noter_etudiant = NoterEtudiantForm(promo_cible=evaluation.get_ressource().get_promo_cible(),
                                            etudiants_a_retirer=etudiant_a_retirer)
    return render_template("enseignant/noter/noter_etudiants.html", form=form_noter_etudiant,
                           etudiants_note=all_recevoir, evaluation=evaluation,
                           est_enseignant=isinstance(current_user, Enseignant), title="Noter les étudiants",
                           subtitle="")


@app.route("/professeur/noter-groupe/<int:id_evaluation>/")
@enseignant_required()
def noter_groupe(id_evaluation):
    evaluation = Evaluation.get_one(id_evaluation)
    all_groupe = session.query(Groupe).filter_by(num_evaluation=id_evaluation).all()
    groupe_a_retier = {groupe.get_id_groupe() for groupe in all_groupe if groupe.get_note_groupe() is not None}
    groupe_note = [groupe for groupe in all_groupe if groupe.get_note_groupe() is not None]
    print(groupe_note)
    form_noter_groupe = NoterGroupeForm(evaluation.get_num_evaluation(), groupe_a_retirer=groupe_a_retier)
    return render_template("enseignant/noter/noter_groupe.html", form=form_noter_groupe, groupe_note=groupe_note,
                           evaluation=evaluation, est_enseignant=isinstance(current_user, Enseignant),
                           title="Noter les groupes", subtitle="")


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
                    obtenir_critere_groupe.set_note_critere_groupe(note)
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
            if critere.get('id_etu', None) != "0":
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
                    obtenir_livrable_groupe.set_note_livrable_groupe(note)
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
                    obtenir_bonus_groupe.set_note_bonus_groupe(note)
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
                                                 id_evaluation=num_evaluation,
                                                 note_etu=note_final,
                                                 note_auto_eval=0)
                    db.session.add(obtenir_total)
                    db.session.commit()
            else:
                groupe = Groupe.get_one(id_groupe)
                groupe.set_note_groupe(note_final)
                db.session.commit()

    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de la mise à jour de la grille : " + str(e), "danger")
        return jsonify({'success': False, 'error': str(e)})

    return jsonify({'success': True})


@app.route("/professeur/noter-sae-individuel/<int:num_evaluation>/etudiant/<int:id_etudiant>/", methods=("POST", "GET"))
@enseignant_required()
def donner_note_final_individuel(num_evaluation, id_etudiant):
    note = ObtenirTotal.get_one(id_etudiant, num_evaluation).get_note_etudiant() if ObtenirTotal.get_one(id_etudiant,
                                                                                                         num_evaluation) else 0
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
    return redirect(url_for('noter_etudiant_menu_SAE_individuel', id_evaluation=num_evaluation))


@app.route("/professeur/noter-sae-individuel/<int:id_evaluation>/", defaults={'id_etudiant': None},
           methods=("POST", "GET"))
@app.route("/professeur/noter-sae-individuel/<int:id_evaluation>/etudiant/<int:id_etudiant>", methods=("POST", "GET"))
@enseignant_required()
def noter_grille_SAE_individuel(id_evaluation, id_etudiant):
    evaluation = Evaluation.get_one(id_evaluation)

    from EvalO.model.grille_note import GrilleNoteEtudiantIndividuel

    note_critere = GrilleNoteEtudiantIndividuel(id_etudiant, id_evaluation)

    print(note_critere.get_grille_notes())

    if id_etudiant is not None:
        etudiant = Etudiant.get_one(id_etudiant)

        membres_groupe = [etudiant]

        form = BaremeForm(evaluation=evaluation)

        return render_template("enseignant/noter/grille_SAE_individuel.html",
                               est_enseignant=isinstance(current_user, Enseignant), title="Noter les étudiants",
                               subtitle="",
                               membres_groupe=membres_groupe, form=form, evaluation=evaluation, etudiant=etudiant,
                               id_etudiant=etudiant.get_id_etudiant(),
                               note_critere=note_critere, ObtenirLivrable=ObtenirLivrable, ObtenirBonus=ObtenirBonus,
                               ObtenirTotal=ObtenirTotal, Recevoir=Recevoir)
    else:

        all_recevoir = session.query(Recevoir).filter_by(num_evaluation=id_evaluation).all()
        etudiant_a_retirer = {etudiant_note.get_etudiant(etudiant_note.get_id_etudiant()) for etudiant_note in
                              all_recevoir}
        form_noter_etudiant = ChoisirEtudiantForm(promo_cible=evaluation.get_ressource().get_promo_cible(),
                                                  etudiants_a_retirer=etudiant_a_retirer)
        if form_noter_etudiant.validate_on_submit():
            print("hello?")
            etudiant = Etudiant.get_one(form_noter_etudiant.combo_box_etudiant.data)

            membres_groupe = [etudiant]

            form = BaremeForm(evaluation=evaluation)

            return render_template("enseignant/noter/grille_SAE_individuel.html",
                                   est_enseignant=isinstance(current_user, Enseignant), title="Noter les étudiants",
                                   subtitle="",
                                   membres_groupe=membres_groupe, form=form, evaluation=evaluation, etudiant=etudiant,
                                   id_etudiant=etudiant.get_id_etudiant(),
                                   note_critere=note_critere, ObtenirLivrable=ObtenirLivrable,
                                   ObtenirBonus=ObtenirBonus,
                                   ObtenirTotal=ObtenirTotal, Recevoir=Recevoir)

        return redirect(url_for('noter_etudiant_menu_SAE_individuel', id_evaluation=id_evaluation))


@app.route("/professeur/noter-sae-groupe/<int:id_evaluation>/", defaults={'id_groupe': None}, methods=("POST", "GET"))
@app.route("/professeur/noter-sae-groupe/<int:id_evaluation>/etudiant/<int:id_groupe>", methods=("POST", "GET"))
@enseignant_required()
def noter_grille_SAE_groupe(id_evaluation, id_groupe):
    evaluation = Evaluation.get_one(id_evaluation)

    # from EvalO.model.grille_note import GrilleNoteEtudiantIndividuel

    # note_critere = GrilleNoteEtudiantIndividuel(id_etudiant, id_evaluation)

    # print(note_critere.get_grille_notes())

    # if id_etudiant is not None:
    #     etudiant = Etudiant.get_one(id_etudiant)

    #     membres_groupe = [etudiant]

    #     form = BaremeForm(evaluation=evaluation)

    #     return render_template("grille_SAE_individuel.html",est_enseignant=isinstance(current_user, Enseignant), title="Noter les étudiants", subtitle="",
    #                            membres_groupe=membres_groupe, form=form, evaluation=evaluation, etudiant=etudiant, id_etudiant=etudiant.get_id_etudiant(),
    #                            note_critere=note_critere, ObtenirLivrable=ObtenirLivrable, ObtenirBonus=ObtenirBonus,
    #                            ObtenirTotal=ObtenirTotal, Recevoir=Recevoir)
    # else:

    evaluation = Evaluation.get_one(id_evaluation)
    all_groupe = session.query(Groupe).filter_by(num_evaluation=id_evaluation).all()
    groupe_a_retier = {groupe.get_id_groupe() for groupe in all_groupe if groupe.get_note_groupe() is not None}
    form_noter_groupe = ChoisirGroupeForm(evaluation.get_num_evaluation(), groupe_a_retirer=groupe_a_retier)
    if form_noter_groupe.validate_on_submit():
        groupe = Groupe.get_one(form_noter_groupe.combo_box_groupe.data)
        print("le groupe choisi est :" + str(groupe.get_id_groupe()))

        appartenir = session.query(Appartenir).filter_by(id_groupe=groupe.get_id_groupe()).all()

        membres_groupe = []

        for app in appartenir:
            membre = Etudiant.get_one(app.get_id_etudiant())
            membres_groupe.append(membre)

        form = BaremeForm(evaluation=evaluation)

        return render_template("enseignant/noter/grille_SAE_groupe.html",
                               est_enseignant=isinstance(current_user, Enseignant), title="Noter les groupes",
                               subtitle="",
                               membre_du_groupe=membres_groupe, form=form, evaluation=evaluation, groupe=groupe,
                               id_groupe=groupe.get_id_groupe(),
                               ObtenirLivrable=ObtenirLivrable, ObtenirBonus=ObtenirBonus,
                               ObtenirTotal=ObtenirTotal, Recevoir=Recevoir)

    return redirect(url_for('noter_etudiants_menu_SAE_groupe', id_evaluation=id_evaluation))


@app.route("/professeur/noter-etudiant/menu/<int:id_evaluation>/")
@enseignant_required()
def noter_etudiant_menu_SAE_individuel(id_evaluation):
    evaluation = Evaluation.get_one(id_evaluation)
    all_recevoir = session.query(Recevoir).filter_by(num_evaluation=id_evaluation).all()
    etudiant_a_retirer = {etudiant_note.get_etudiant(etudiant_note.get_id_etudiant()) for etudiant_note in all_recevoir}
    form_noter_etudiant = ChoisirEtudiantForm(promo_cible=evaluation.get_ressource().get_promo_cible(),
                                              etudiants_a_retirer=etudiant_a_retirer)
    return render_template("enseignant/noter/noter_etudiant_menu_SAE_individuel.html",
                           est_enseignant=isinstance(current_user, Enseignant),
                           title="Noter les étudiants", subtitle="", form=form_noter_etudiant, evaluation=evaluation,
                           etudiants_note=all_recevoir)


@app.route("/professeur/noter-groupe/menu/<int:id_evaluation>/")
@enseignant_required()
def noter_etudiants_menu_SAE_groupe(id_evaluation):
    evaluation = Evaluation.get_one(id_evaluation)
    all_groupe = session.query(Groupe).filter_by(num_evaluation=id_evaluation).all()
    groupe_a_retier = {groupe.get_id_groupe() for groupe in all_groupe if groupe.get_note_groupe() is not None}
    groupe_note = [groupe for groupe in all_groupe if groupe.get_note_groupe() is not None]
    form_noter_groupe = NoterGroupeForm(evaluation.get_num_evaluation(), groupe_a_retirer=groupe_a_retier)
    return render_template("enseignant/noter/noter_etudiants_menu_SAE_groupe.html", form=form_noter_groupe,
                           groupe_note=groupe_note, evaluation=evaluation,
                           est_enseignant=isinstance(current_user, Enseignant), title="Noter les groupes", subtitle="")


@app.route("/noter-etudiant/ajouter/<int:id_evaluation>/", methods=("POST",))
@enseignant_required()
def insert_note(id_evaluation):
    evaluation = Evaluation.get_one(id_evaluation)
    etudiants_note = session.query(Recevoir).filter_by(num_evaluation=id_evaluation).all()
    etudiant_a_retirer = {etudiant_note.get_etudiant(etudiant_note.get_id_etudiant()) for etudiant_note in
                          etudiants_note}
    form_noter_etudiant = NoterEtudiantForm(promo_cible=evaluation.get_ressource().get_promo_cible(),
                                            etudiants_a_retirer=etudiant_a_retirer)
    if form_noter_etudiant.validate_on_submit():
        if form_noter_etudiant.note.data <= 0 or form_noter_etudiant.note.data >= 20:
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


@app.route("/noter-etudiant/ajouter/groupe/<int:id_evaluation>/", methods=("POST",))
@enseignant_required()
def insert_note_groupe(id_evaluation):
    evaluation = Evaluation.get_one(id_evaluation)
    all_groupe = session.query(Groupe).filter_by(num_evaluation=id_evaluation).all()
    groupe_a_retier = {groupe.get_id_groupe() for groupe in all_groupe if groupe.get_note_groupe() is not None}
    form_noter_groupe = NoterGroupeForm(evaluation.get_num_evaluation(), groupe_a_retirer=groupe_a_retier)
    if form_noter_groupe.validate_on_submit():
        if form_noter_groupe.note.data <= 0 or form_noter_groupe.note.data >= 20:
            flash("La note doit être comprise entre 0 et 20.", "warning")
        else:
            try:
                groupe = Groupe.get_one(form_noter_groupe.combo_box_groupe.data)
                groupe.set_note_groupe(form_noter_groupe.note.data)

                for membre in groupe.membres_du_groupe():
                    nouvelle_note = Recevoir(id_etudiant=membre.get_id_etudiant(),
                                             num_evaluation=id_evaluation,
                                             note_finale=form_noter_groupe.note.data)
                    db.session.add(nouvelle_note)
                db.session.commit()
            except Exception as e:
                db.session.rollback()
                flash("Erreur lors de l'insertion de la note : " + str(e), "danger")
    return redirect(url_for('noter_groupe', id_evaluation=id_evaluation))


@app.route("/noter-etudiant/supprimer/<int:id_evaluation>/etudiant/<int:id_etudiant>/", methods=("POST", "GET"))
@enseignant_required()
def erase_note_simple(id_evaluation, id_etudiant):
    try:
        db.session.query(Recevoir).filter_by(num_evaluation=id_evaluation, id_etudiant=id_etudiant).delete()
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de la suppression de la note : " + str(e), "danger")
    return redirect(url_for('noter_etudiant', id_evaluation=id_evaluation))


@app.route("/noter-etudiant/supprimer-groupe/<int:id_evaluation>/groupe/<int:id_groupe>/", methods=("POST", "GET"))
@enseignant_required()
def erase_note_groupe(id_evaluation, id_groupe):
    try:
        groupe = Groupe.get_one(id_groupe)
        groupe.set_note_groupe(None)

        for membre in groupe.membres_du_groupe():
            recevoir = Recevoir.get_one(membre.get_id_etudiant(), id_evaluation)
            if recevoir:
                db.session.delete(recevoir)

        db.session.commit()
    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de la suppression de la note : " + str(e), "danger")
    return redirect(url_for('noter_groupe', id_evaluation=id_evaluation))


@app.route("/noter-etudiant/supprimer/<int:id_evaluation>/etudiant/<int:id_etudiant>/", methods=("POST", "GET"))
@enseignant_required()
def erase_note_SAE_individuel(id_evaluation, id_etudiant):
    try:
        db.session.query(Recevoir).filter_by(num_evaluation=id_evaluation, id_etudiant=id_etudiant).delete()

        db.session.query(ObtenirTotal).filter_by(id_evaluation=id_evaluation, id_etudiant=id_etudiant).delete()

        eval = Evaluation.get_one(id_evaluation)
        criteres = eval.get_relation_critere()
        livrables = eval.get_relation_livrables()
        bonuses = eval.get_relation_bonus()

        for critere in criteres:
            obtenir_critere = ObtenirCritere.get_one(id_etudiant, id_evaluation, critere.get_id_critere())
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
    return redirect(url_for('noter_etudiant_menu_SAE_individuel', id_evaluation=id_evaluation))


@app.route("/feedback/<int:id_evaluation>/etudiant/<int:id_etudiant>/")
@enseignant_required()
def feedback(id_evaluation, id_etudiant):
    evaluation = Evaluation.get_one(id_evaluation)
    etudiant = Etudiant.get_one(id_etudiant)
    recevoir = session.query(Recevoir).filter_by(num_evaluation=id_evaluation, id_etudiant=id_etudiant).first()
    if recevoir.feedback is not None:
        form_feedback = FeedbackForm(feedback=recevoir.get_feedback())
    else:
        form_feedback = FeedbackForm()
    return render_template("enseignant/noter/feedback.html", form=form_feedback, evaluation=evaluation,
                           etudiant=etudiant, est_enseignant=isinstance(current_user, Enseignant),
                           title="Donner un feedback", subtitle="")


@app.route("/feedback/submit/<int:id_evaluation>/etudiant/<int:id_etudiant>/", methods=("POST",))
@enseignant_required()
def submit_feedback(id_evaluation, id_etudiant):
    form_feedback = FeedbackForm()
    if form_feedback.validate_on_submit():
        try:
            recevoir = session.query(Recevoir).filter_by(num_evaluation=id_evaluation, id_etudiant=id_etudiant).first()
            recevoir.set_feedback(form_feedback.feedback.data)

            db.session.commit()
            flash("Feedback enregistré avec succès.", "success")
        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de l'enregistrement du feedback : " + str(e), "danger")
    return redirect(url_for('noter_etudiant', id_evaluation=id_evaluation))

@app.route("/professeur/noter-evaluation/<int:promo_cible>/")
@enseignant_required()
def noter_evaluation_menu(promo_cible):
    les_ressources = Ressource.all()
    return render_template("enseignant/noter/noter_evaluation_menu.html", ressources=les_ressources, est_enseignant=isinstance(current_user, Enseignant), title="Noter une évaluation", subtitle="Choisir une evaluation", promo_cible=promo_cible)