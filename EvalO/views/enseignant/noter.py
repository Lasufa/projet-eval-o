from EvalO.app import app, session, db
from EvalO.model import *
from EvalO.forms import *

from flask import render_template, request, redirect, url_for, flash, jsonify

from flask_login import current_user
from EvalO.model.authentification import enseignant_required

@app.route("/professeur/noter-etudiant/<int:num_evaluation>")
@enseignant_required()
def noter_etudiant(num_evaluation):
    evaluation = Evaluation.get_one(num_evaluation)
    etudiants_notes = session.query(Recevoir).filter_by(num_evaluation=num_evaluation).all()
    etudiant_a_retirer =  {etudiant_note.get_etudiant(etudiant_note.get_id_etudiant()) for etudiant_note in etudiants_notes}
    form_noter_etudiant = NoterEtudiantForm(promo_cible=evaluation.get_ressource().get_promo_cible(), etudiants_a_retirer=etudiant_a_retirer)
    return render_template("enseignant/noter/noter_etudiants.html",
                           form=form_noter_etudiant,
                           etudiants_note=etudiants_notes,
                           evaluation=evaluation,
                           est_enseignant=isinstance(current_user, Enseignant),
                           title="Noter les étudiants",
                           subtitle="")


@app.route("/professeur/noter-groupe/<int:num_evaluation>")
@enseignant_required()
def noter_groupe(num_evaluation):
    evaluation = Evaluation.get_one(num_evaluation)
    groupes = session.query(Groupe).filter_by(num_evaluation=num_evaluation).all()
    groupe_a_retier =  {groupe.get_id_groupe() for groupe in groupes if groupe.get_note_groupe() is not None}
    groupes_note = [groupe for groupe in groupes if groupe.get_note_groupe() is not None]
    form_noter_groupe = NoterGroupeForm(evaluation.get_num_evaluation(), groupe_a_retirer=groupe_a_retier)
    return render_template("enseignant/noter/noter_groupe.html",
                           form=form_noter_groupe,
                           groupes_note=groupes_note,
                           evaluation=evaluation,
                           est_enseignant=isinstance(current_user, Enseignant),
                           title="Noter les groupes",
                           subtitle="")


@app.route('/update_grille', methods=['POST'])
@enseignant_required()
def update_grille():
    data = request.get_json()  # get the JSON sent from JS
    if not data:
        flash("Aucune donnée reçue.", "danger")
        return jsonify({'success': False})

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
            note_critere = critere['note']
            if critere.get('id_etu', None) != "0":
                id_etu = critere['id_etu']
                obtenir_critere = ObtenirCritere.get_one(id_etu, num_evaluation, id_critere)
                if obtenir_critere:
                    obtenir_critere.set_note_critere(note_critere)
                    db.session.commit()
                    print("obtenir_critere mise a jour")
                else:
                    new_obtenir_critere = ObtenirCritere(id_etudiant=id_etu,
                                                    id_critere=id_critere,
                                                    num_evaluation=num_evaluation,
                                                    note_critere_etudiant=note_critere)
                    db.session.add(new_obtenir_critere)
                    db.session.commit()
            else:
                obtenir_critere_groupe = ObtenirCritereGroupe.get_one(id_groupe, num_evaluation, id_critere)
                if obtenir_critere_groupe:
                    obtenir_critere_groupe.set_note_critere(note_critere)
                    db.session.commit()
                else:
                    new_obtenir_critere_groupe = ObtenirCritereGroupe(id_groupe=id_groupe,
                                                    id_critere=id_critere,
                                                    num_evaluation=num_evaluation,
                                                    note_critere_groupe=note_critere)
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

        for id_etu, note_finale in total_par_etudiant.items():
            if id_etu != "0":
                obtenir_total = ObtenirTotal.get_one(id_etu, num_evaluation)
                if obtenir_total:
                    obtenir_total.set_note_etudiant(note_finale)
                    db.session.commit()
                else:
                    obtenir_total = ObtenirTotal(id_etudiant=id_etu,
                                        num_evaluation=num_evaluation,
                                        note_etu=note_finale,
                                        note_auto_eval=0)
                    db.session.add(obtenir_total)
                    db.session.commit()
            else:
                groupe = Groupe.get_one(id_groupe)
                groupe.set_note_groupe(note_finale)
                db.session.commit()

            print("obtenir_total mise a jour")

        if grille.get('github'):
            for id_etu, note in grille['github'].items():
                if id_etu == "0":
                    groupe = Groupe.get_one(id_groupe)
                    groupe.set_note_git(note)
                    db.session.commit()
                else:
                    obtenir_total = ObtenirTotal.get_one(id_etu, num_evaluation)
                    obtenir_total.set_note_git_etudiant(note)
                    db.session.commit()
            print("note git mis a jour")

                    

    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de la mise à jour de la grille : " + str(e), "danger")
        return jsonify({'success': False, 'error': str(e)})
    
    return jsonify({'success': True})


@app.route("/professeur/noter-sae-individuel/<int:num_evaluation>/etudiant/<int:id_etudiant>/note-final", methods=["POST","GET"])
@enseignant_required()
def donner_note_final_individuel(num_evaluation, id_etudiant):
    print("je passe ici")
    note = ObtenirTotal.get_one(id_etudiant, num_evaluation).get_note_etudiant() if ObtenirTotal.get_one(id_etudiant, num_evaluation) else 0
    form_bareme = BaremeForm(evaluation=Evaluation.get_one(num_evaluation))
    total_pts = form_bareme.total_individuel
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
def donner_note_final_SAE_groupe(num_evaluation, type_notation, id_etudiant, id_groupe):
    id_enseignant = current_user.get_id_enseignant()

    form_bareme = BaremeForm(evaluation=Evaluation.get_one(num_evaluation))
    try:
        # ───────── NOTE INDIVIDUELLE ─────────
        if type_notation == 'individuelle':
            obtenir_total = ObtenirTotal.get_one(id_etudiant, num_evaluation)
            if obtenir_total:
                total_pts = form_bareme.total_individuel
                note = obtenir_total.get_note_etudiant()
                note_finale = (note / total_pts) * 20 if total_pts != 0 else 0
            else:
                flash("Aucune note trouvée pour cet étudiant.", "danger")
                return redirect(url_for('noter_grille_SAE_groupe',
                                        num_evaluation=num_evaluation,
                                        id_groupe=id_groupe))

        # ───────── NOTE DE GROUPE AJUSTÉE PAR LES COMMITS ─────────
        elif type_notation == 'groupe' and id_groupe is not None:
            groupe = Groupe.get_one(id_groupe)
            if groupe.get_note_groupe() is not None:
                # 1. Note brute de groupe sur 20
                total_pts_groupe = form_bareme.total_groupe
                note_groupe_sur_20 = (groupe.get_note_groupe() / total_pts_groupe) * 20 if total_pts_groupe != 0 else 0

                # 2. Total des commits du groupe (stocké dans note_git_groupe)
                total_commits_groupe = groupe.get_note_git_groupe() if groupe.get_note_git_groupe() is not None else 0

                # 3. Nombre de membres du groupe pour calculer la moyenne des commits
                appartenir = session.query(Appartenir).filter_by(id_groupe=id_groupe).all()
                nb_membres = len(appartenir)

                if nb_membres > 0 and total_commits_groupe > 0:
                    # 4. Moyenne des commits
                    moyenne_commits = total_commits_groupe / nb_membres

                    # 5. Récupérer le nombre de commits de l'étudiant
                    obtenir_total_etudiant = ObtenirTotal.get_one(id_etudiant, num_evaluation)
                    nb_commits_etudiant = 0
                    if obtenir_total_etudiant and obtenir_total_etudiant.get_note_git_etudiant() is not None:
                        nb_commits_etudiant = obtenir_total_etudiant.get_note_git_etudiant()

                    # 6. Calcul de la proportion
                    proportion = nb_commits_etudiant / moyenne_commits

                    # 7. Application de la formule :
                    # Si proportion >= 1 (nb commits étudiant >= moyenne) :
                    #     -> note étudiant = note groupe
                    # Sinon (proportion < 1) :
                    #     -> note étudiant = note groupe * proportion
                    if proportion >= 1:
                        note_finale = note_groupe_sur_20
                    else:
                        note_finale = note_groupe_sur_20 * proportion
                else:
                    # Pas de données de commits -> note de groupe brute pour l'étudiant
                    note_finale = note_groupe_sur_20
            else:
                flash("Aucune note trouvée pour ce groupe.", "danger")
                return redirect(url_for('noter_grille_SAE_groupe',
                                        num_evaluation=num_evaluation,
                                        id_groupe=id_groupe))

        # ───────── NOTE ÉQUITABLE ─────────
        elif type_notation == 'equitable' and id_groupe is not None:
            groupe = Groupe.get_one(id_groupe)
            obtenir_total = ObtenirTotal.get_one(id_etudiant, num_evaluation)
            if groupe.get_note_groupe() and obtenir_total:

                note_groupe = groupe.get_note_groupe()
                note_individuelle = obtenir_total.get_note_etudiant()

                if note_groupe is not None and note_individuelle is not None:
                    total_pts_groupe = form_bareme.total_groupe
                    total_pts_individuel = form_bareme.total_individuel
                    note_finale_groupe = (note_groupe / total_pts_groupe) * 20 if total_pts_groupe != 0 else 0
                    note_finale_individuel = (note_individuelle / total_pts_individuel) * 20 if total_pts_individuel != 0 else 0
                    note_finale = (note_finale_individuel + note_finale_groupe) / 2
                else:
                    flash("Données insuffisantes pour calculer la note finale.", "danger")
                    return redirect(url_for('noter_grille_SAE_groupe',
                                            num_evaluation=num_evaluation,
                                            id_groupe=id_groupe))
            else:
                flash("Données insuffisantes pour calculer la note finale.", "danger")
                return redirect(url_for('noter_grille_SAE_groupe',
                                        num_evaluation=num_evaluation,
                                        id_groupe=id_groupe))

        else:
            flash("Données insuffisantes pour calculer la note finale.", "danger")
            return redirect(url_for('noter_grille_SAE_groupe',
                                    num_evaluation=num_evaluation,
                                    id_groupe=id_groupe))

        # ───────── MISE À JOUR DE Recevoir ─────────
        recevoir = Recevoir.get_one(id_etudiant, num_evaluation)
        if recevoir:
            recevoir.set_note_finale(round(note_finale, 2))
            db.session.commit()
        else:
            new_recevoir = Recevoir(id_etudiant=id_etudiant,
                                    num_evaluation=num_evaluation,
                                    note_finale=round(note_finale, 2))
            db.session.add(new_recevoir)
            db.session.commit()

        flash(f"Note finale ajoutée : {round(note_finale, 2)}/20", "success")

        # ───────── MISE À JOUR DE Remplir (type de notation choisi) ─────────
        remplir = Remplir.get_one(id_etudiant, num_evaluation, id_enseignant)
        if remplir:
            remplir.set_note_individuelle_choisi(type_notation)
            db.session.commit()
        else:
            new_remplir = Remplir(id_etudiant=id_etudiant,
                                  num_evaluation=num_evaluation,
                                  id_enseignant=id_enseignant,
                                  note_individuelle_choisi=type_notation)
            db.session.add(new_remplir)
            db.session.commit()

        return redirect(url_for('noter_grille_SAE_groupe',
                                num_evaluation=num_evaluation,
                                id_groupe=id_groupe))

    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de l'insertion de la note finale : " + str(e), "danger")
        return redirect(url_for('noter_grille_SAE_groupe',
                                num_evaluation=num_evaluation,
                                id_groupe=id_groupe))

@app.route("/professeur/noter-sae-individuel/<int:num_evaluation>", defaults={'id_etudiant':None}, methods=["POST","GET"])
@app.route("/professeur/noter-sae-individuel/<int:num_evaluation>/etudiant/<int:id_etudiant>", methods=["POST","GET"])
@enseignant_required()
def noter_grille_SAE_individuel(num_evaluation, id_etudiant):
    evaluation = Evaluation.get_one(num_evaluation)

    note_critere = GrilleNoteEtudiantIndividuel(id_etudiant, num_evaluation)

    if id_etudiant is not None:

        etudiant = Etudiant.get_one(id_etudiant)

        membres_groupe = [etudiant]

        form = BaremeForm(evaluation=evaluation)

        return render_template("enseignant/noter/grille_SAE_individuel.html",
                               est_enseignant=isinstance(current_user, Enseignant),
                               title="Noter les étudiants",
                               subtitle="",
                               membres_groupe=membres_groupe,
                               form=form,
                               evaluation=evaluation,
                               etudiant=etudiant,
                               id_etudiant=etudiant.get_id_etudiant(),
                               note_critere=note_critere,
                               ObtenirCritere=ObtenirCritere,
                               ObtenirLivrable=ObtenirLivrable,
                               ObtenirBonus=ObtenirBonus,
                               ObtenirTotal=ObtenirTotal,
                               Recevoir=Recevoir)
    else:
        etudiants_notes = session.query(Recevoir).filter_by(num_evaluation=num_evaluation).all()
        etudiant_a_retirer =  {etudiant_note.get_etudiant(etudiant_note.get_id_etudiant()) for etudiant_note in etudiants_notes}
        form_noter_etudiant = ChoisirEtudiantForm(promo_cible=evaluation.get_ressource().get_promo_cible(), etudiants_a_retirer=etudiant_a_retirer)
        if form_noter_etudiant.validate_on_submit():
            etudiant = Etudiant.get_one(form_noter_etudiant.get_combo_box_etudiant())

            membres_groupe = [etudiant]

            form = BaremeForm(evaluation=evaluation)

            return render_template("enseignant/noter/grille_SAE_individuel.html",
                                   est_enseignant=isinstance(current_user, Enseignant),
                                   title="Noter les étudiants",
                                   subtitle="",
                                   membres_groupe=membres_groupe,
                                   form=form,
                                   evaluation=evaluation,
                                   etudiant=etudiant,
                                   id_etudiant=etudiant.get_id_etudiant(),
                                   note_critere=note_critere,
                                   ObtenirCritere=ObtenirCritere,
                                   ObtenirLivrable=ObtenirLivrable,
                                   ObtenirBonus=ObtenirBonus,
                                   ObtenirTotal=ObtenirTotal,
                                   Recevoir=Recevoir)
        
        return redirect(url_for('noter_etudiant_menu_SAE_individuel', num_evaluation=num_evaluation))


@app.route("/professeur/noter-sae-groupe/<int:num_evaluation>", defaults={'id_groupe':None}, methods=["POST","GET"])
@app.route("/professeur/noter-sae-groupe/<int:num_evaluation>/etudiant/<int:id_groupe>", methods=["POST","GET"])
@enseignant_required()
def noter_grille_SAE_groupe(num_evaluation, id_groupe):

    print("yay")
    print(id_groupe)
    evaluation = Evaluation.get_one(num_evaluation)
    groupes = session.query(Groupe).filter_by(num_evaluation=num_evaluation).all()
    groupe_a_retier =  {groupe.get_id_groupe() for groupe in groupes if groupe.get_note_groupe() is not None}
    form_noter_groupe = ChoisirGroupeForm(evaluation.get_num_evaluation(), groupe_a_retirer=groupe_a_retier)

    if form_noter_groupe.validate_on_submit() or id_groupe is not None:
        if id_groupe is not None:
            groupe = Groupe.get_one(id_groupe)
            note_critere = GrilleNoteGroupe(id_groupe, num_evaluation)
        else:
            groupe = Groupe.get_one(form_noter_groupe.get_combo_box_groupe())
            note_critere = GrilleNoteGroupe(form_noter_groupe.get_combo_box_groupe(), num_evaluation)

        appartenir = session.query(Appartenir).filter_by(id_groupe=groupe.get_id_groupe()).all()

        membres_groupe = []

        for relation_appartenir in appartenir:
            membre = Etudiant.get_one(relation_appartenir.get_id_etudiant())
            membres_groupe.append(membre)

        form = BaremeForm(evaluation=evaluation)

        return render_template("enseignant/noter/grille_SAE_groupe.html",
                               est_enseignant=isinstance(current_user, Enseignant),
                               title="Noter les groupes", subtitle="",
                               membres_groupe=membres_groupe,
                               form=form,
                               evaluation=evaluation, groupe=groupe,
                               id_groupe=groupe.get_id_groupe(),
                               note_critere=note_critere,
                               ObtenirCritere=ObtenirCritere,
                               ObtenirLivrable=ObtenirLivrable,
                               ObtenirBonus=ObtenirBonus,
                               ObtenirTotal=ObtenirTotal,
                               ObtenirLivrableGroupe=ObtenirLivrableGroupe,
                               ObtenirCritereGroupe=ObtenirCritereGroupe,
                               ObtenirBonusGroupe=ObtenirBonusGroupe,
                               Recevoir=Recevoir,Remplir=Remplir)

    return redirect(url_for('noter_etudiants_menu_SAE_groupe', num_evaluation=num_evaluation))


@app.route("/professeur/noter-etudiant-SAE/menu/<int:num_evaluation>")
def noter_etudiant_menu_SAE_individuel(num_evaluation):
    evaluation = Evaluation.get_one(num_evaluation)
    etudiants_notes = session.query(Recevoir).filter_by(num_evaluation=num_evaluation).all()
    etudiant_a_retirer =  {etudiant_note.get_etudiant(etudiant_note.get_id_etudiant()) for etudiant_note in etudiants_notes}
    form_noter_etudiant = ChoisirEtudiantForm(promo_cible=evaluation.get_ressource().get_promo_cible(), etudiants_a_retirer=etudiant_a_retirer)
    return render_template("enseignant/noter/noter_etudiant_menu_SAE_individuel.html",
                           est_enseignant=isinstance(current_user, Enseignant), 
                           title="Noter les étudiants",
                           subtitle="",
                           form=form_noter_etudiant,
                           evaluation=evaluation,
                           etudiants_note=etudiants_notes,
                           Recevoir=Recevoir)

@app.route("/professeur/noter-groupe-SAE/menu/<int:num_evaluation>/")
@enseignant_required()
def noter_etudiants_menu_SAE_groupe(num_evaluation):
    evaluation = Evaluation.get_one(num_evaluation)
    groupes = session.query(Groupe).filter_by(num_evaluation=num_evaluation).all()
    groupe_a_retier =  {groupe.get_id_groupe() for groupe in groupes if groupe.get_note_groupe() is not None}
    groupe_note = [groupe for groupe in groupes if groupe.get_note_groupe() is not None]
    form_noter_groupe = NoterGroupeForm(evaluation.get_num_evaluation(), groupe_a_retirer=groupe_a_retier)
    bareme_form = BaremeForm(evaluation=evaluation)
    return render_template("enseignant/noter/noter_etudiants_menu_SAE_groupe.html",
                           form=form_noter_groupe,
                           groupe_note=groupe_note,
                           evaluation=evaluation,
                           est_enseignant=isinstance(current_user, Enseignant),
                           title="Noter les groupes",
                           subtitle="",
                           bareme_form=bareme_form)



@app.route("/noter-etudiant/ajouter/<int:num_evaluation>", methods=["POST"])
@enseignant_required()
def insert_note(num_evaluation):
    evaluation = Evaluation.get_one(num_evaluation)
    etudiants_note = session.query(Recevoir).filter_by(num_evaluation=num_evaluation).all()
    etudiant_a_retirer =  {etudiant_note.get_etudiant(etudiant_note.get_id_etudiant()) for etudiant_note in etudiants_note}
    form_noter_etudiant = NoterEtudiantForm(promo_cible=evaluation.get_ressource().get_promo_cible(), etudiants_a_retirer=etudiant_a_retirer)
    if form_noter_etudiant.validate_on_submit():
        if form_noter_etudiant.get_note() < 0 or form_noter_etudiant.get_note() > 20:
            flash("La note doit être comprise entre 0 et 20.", "warning")
        else:
            try:
                nouvelle_note = Recevoir(id_etudiant=form_noter_etudiant.get_combo_box_etudiant(),
                                        num_evaluation=num_evaluation,
                                        note_finale=form_noter_etudiant.get_note())
                db.session.add(nouvelle_note)
                db.session.commit()
            except Exception as e:
                db.session.rollback()
                flash("Erreur lors de l'insertion de la note : " + str(e), "danger")
    elif form_noter_etudiant.is_submitted():
        flash("La note doit être comprise entre 0 et 20.", "warning")
    return redirect(url_for('noter_etudiant', num_evaluation=num_evaluation))


@app.route("/noter-etudiant/ajouter/groupe/<int:num_evaluation>", methods=["POST"])
@enseignant_required()
def insert_note_groupe(num_evaluation):
    evaluation = Evaluation.get_one(num_evaluation)
    groupes = session.query(Groupe).filter_by(num_evaluation=num_evaluation).all()
    groupe_a_retier =  {groupe.get_id_groupe() for groupe in groupes if groupe.get_note_groupe() is not None}
    form_noter_groupe = NoterGroupeForm(evaluation.get_num_evaluation(), groupe_a_retirer=groupe_a_retier)
    if form_noter_groupe.validate_on_submit():
        if form_noter_groupe.get_note() < 0 or form_noter_groupe.get_note() > 20:
            flash("La note doit être comprise entre 0 et 20.", "warning")
        else:
            try:
                groupe = Groupe.get_one(form_noter_groupe.get_combo_box_groupe())
                groupe.set_note_groupe(form_noter_groupe.get_note())

                for membre in groupe.membres_du_groupe():
                    nouvelle_note = Recevoir(id_etudiant=membre.get_id_etudiant(),
                                            num_evaluation=num_evaluation,
                                            note_finale=form_noter_groupe.get_note())
                    db.session.add(nouvelle_note)
                db.session.commit()
            except Exception as e:
                db.session.rollback()
                flash("Erreur lors de l'insertion de la note : " + str(e), "danger")
    return redirect(url_for('noter_groupe', num_evaluation=num_evaluation))

@app.route("/noter-etudiant/supprimer/<int:num_evaluation>/etudiant/<int:id_etudiant>", methods=["POST","GET"])
@enseignant_required()
def erase_note_simple(num_evaluation, id_etudiant):
    try:
        db.session.query(Recevoir).filter_by(num_evaluation=num_evaluation, id_etudiant=id_etudiant).delete()
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de la suppression de la note : " + str(e), "danger")
    return redirect(url_for('noter_etudiant', num_evaluation=num_evaluation))


@app.route("/noter-etudiant/supprimer-groupe/<int:num_evaluation>/groupe/<int:id_groupe>", methods=["POST","GET"])
@enseignant_required()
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


@app.route("/noter-etudiant-SAE/supprimer/<int:num_evaluation>/etudiant/<int:id_etudiant>", methods=["POST","GET"])
@enseignant_required()
def erase_note_SAE_individuel(num_evaluation, id_etudiant):
    try:
        db.session.query(Recevoir).filter_by(num_evaluation=num_evaluation, id_etudiant=id_etudiant).delete()

        db.session.query(ObtenirTotal).filter_by(num_evaluation=num_evaluation, id_etudiant=id_etudiant).delete()
        
        evaluation = Evaluation.get_one(num_evaluation)
        criteres = evaluation.get_relation_critere()
        livrables = evaluation.get_relation_livrables()
        bonuses = evaluation.get_relation_bonus()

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

@app.route("/noter-etudiants/supprimer-SAE-groupe/<int:num_evaluation>/groupe/<int:id_groupe>", methods=["POST","GET"])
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
            
            evaluation = Evaluation.get_one(num_evaluation)
            criteres = evaluation.get_relation_critere()
            livrables = evaluation.get_relation_livrables()
            bonuses = evaluation.get_relation_bonus()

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

@app.route("/feedback/<int:num_evaluation>/etudiant/<int:id_etudiant>")
@enseignant_required()
def feedback(num_evaluation, id_etudiant):
    evaluation = Evaluation.get_one(num_evaluation)
    etudiant = Etudiant.get_one(id_etudiant)
    recevoir = session.query(Recevoir).filter_by(num_evaluation=num_evaluation, id_etudiant=id_etudiant).first()
    if recevoir.get_feedback() is not None:
        form_feedback = FeedbackForm(feedback=recevoir.get_feedback())
    else:
        form_feedback = FeedbackForm()
    return render_template("enseignant/noter/feedback.html",
                           form=form_feedback,
                           evaluation=evaluation, etudiant=etudiant,
                           est_enseignant=isinstance(current_user, Enseignant),
                           title="Donner un feedback",
                           subtitle="")


@app.route("/feedback/submit/<int:num_evaluation>/etudiant/<int:id_etudiant>", methods=["POST",])
@enseignant_required()
def submit_feedback(num_evaluation, id_etudiant):
    form_feedback = FeedbackForm()
    if form_feedback.validate_on_submit():
        try:
            recevoir = session.query(Recevoir).filter_by(num_evaluation=num_evaluation, id_etudiant=id_etudiant).first()
            recevoir.set_feedback(form_feedback.get_feedback())

            db.session.commit()
            flash("Feedback enregistré avec succès.", "success")
        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de l'enregistrement du feedback : " + str(e), "danger")
    return redirect(url_for('noter_etudiant', num_evaluation=num_evaluation))

@app.route("/professeur/noter-evaluation/<int:promo_cible>")
@enseignant_required()
def noter_evaluation_menu(promo_cible):
    ressources = Ressource.all()
    return render_template("enseignant/noter/noter_evaluation_menu.html",
                           ressources=ressources,
                           est_enseignant=isinstance(current_user, Enseignant),
                           title="Noter une évaluation",
                           subtitle="Choisir une evaluation",
                           promo_cible=promo_cible)



@app.route("/professeur/evaluations/<int:num_evaluation>/criteres/<int:id_critere>/groupes/<int:id_groupe>/etudiants/<int:id_etudiant>/note-SAE/feedback"
           , methods=["GET"])
@app.route("/professeur/evaluations/<int:num_evaluation>/criteres/<int:id_critere>/etudiants/<int:id_etudiant>/note-SAE/feedback", defaults={'id_groupe':None}, methods=["GET"])
def feedback_SAE_individuel(num_evaluation, id_groupe , id_critere, id_etudiant):

    print("la")
    print(id_groupe)

    evaluation = Evaluation.get_one(num_evaluation)
    groupe = Groupe.get_one(id_groupe)
    print(groupe)
    critere = Critere.get_one(num_evaluation, id_critere)
    etudiant = Etudiant.get_one(id_etudiant)

    obtenir_critere = ObtenirCritere.get_one(id_etudiant, num_evaluation, id_critere)
    if obtenir_critere:
        form = FeedbackForm(obtenir_critere.get_feedback_critere())
    else:
        form = FeedbackForm()

    if evaluation.get_ressource().ressource_est_en_groupe():
        route_retour = url_for('noter_grille_SAE_groupe', id_groupe=id_groupe, num_evaluation=num_evaluation)
        
    else:
        route_retour = url_for('noter_grille_SAE_individuel', id_etudiant=id_etudiant, num_evaluation=num_evaluation)

    return render_template("enseignant/noter/feedback_SAE_individuel.html", route_retour=route_retour, 
                           groupe=groupe, critere=critere, etudiant=etudiant, evaluation=evaluation,
                           form=form)

@app.route("/professeur/evaluations/<int:num_evaluation>/criteres/<int:id_critere>/etudiants/<int:id_etudiant>/note-SAE/feedback", defaults={'id_groupe':None}, methods=["POST"])
@app.route("/professeur/evaluations/<int:num_evaluation>/criteres/<int:id_critere>/groupes/<int:id_groupe>/etudiants/<int:id_etudiant>/note-SAE/feedback",
           methods=["POST"])
def submit_feedback_SAE_individuel(num_evaluation, id_critere, id_etudiant, id_groupe):

    evaluation = Evaluation.get_one(num_evaluation)

    obtenir_critere = ObtenirCritere.get_one(id_etudiant, num_evaluation, id_critere)

    if obtenir_critere:
        form = FeedbackForm(obtenir_critere.get_feedback_critere())
    else:
        form = FeedbackForm()

    if form.validate_on_submit():
        feedback = form.feedback.data.strip()

        try:
            if obtenir_critere:
                obtenir_critere.set_feedback_critere(feedback)
                db.session.commit() 
                flash("Feedback mis à jour avec succès.", "success")

            else:
                new_obtenir_critere = ObtenirCritere(id_etudiant=id_etudiant, id_critere=id_critere, num_evaluation=num_evaluation, feedback_critere=feedback,
                                                     note_critere_etudiant=0)
                db.session.add(new_obtenir_critere)
                db.session.commit()
                flash("Feedback enregistré avec succès.", "success")
        except Exception as e:
            db.session.rollback() 
            flash("Erreur lors de l'enregistrement du feedback : " + str(e), "danger") 
    
    if evaluation.get_ressource().ressource_est_en_groupe():
        return redirect(url_for('feedback_SAE_individuel', num_evaluation=num_evaluation, id_critere=id_critere, id_etudiant=id_etudiant, id_groupe=id_groupe))
    else:
        return redirect(url_for('feedback_SAE_individuel', num_evaluation=num_evaluation, id_critere=id_critere, id_etudiant=id_etudiant))



