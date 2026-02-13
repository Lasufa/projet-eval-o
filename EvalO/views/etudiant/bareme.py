from EvalO.app import app, db
from EvalO.model import *
from EvalO.forms import *

from flask import render_template, redirect, url_for, flash, request

from EvalO.model.authentification import etudiant_required

@app.route("/etudiant/<int:id_etudiant>/<string:vue_associee>/bareme/<int:num_evaluation>")
@etudiant_required()
def bareme_evaluation(id_etudiant, num_evaluation, vue_associee):
    evaluation = Evaluation.get_one(num_evaluation)
    if not evaluation:
        flash("Évaluation introuvable", "error")
        return redirect(url_for("main_page"))
    
    etudiant = Etudiant.get_one(id_etudiant)
    if not etudiant:
        flash("Étudiant introuvable", "error")
        return redirect(url_for("main_page"))

    appartenance = (
        db.session.query(Appartenir)
        .join(Groupe)
        .filter(
            Appartenir.id_etudiant == id_etudiant,
            Groupe.num_evaluation == num_evaluation
        )
        .first()
    )
    
    groupe_etudiant = appartenance.get_relation_groupe() if appartenance else None
    
    if groupe_etudiant:
        membres_groupe = [
            appartenance_groupe.get_relation_etudiant()
            for appartenance_groupe in groupe_etudiant.get_relation_appartenir()
        ]
    else:
        membres_groupe = [etudiant]
    
    formulaire_evaluation = BaremeForm(evaluation)
    
    notes_criteres = {}
    notes_criteres_groupe = {}
    
    for _, acs_associes in formulaire_evaluation.criteres_par_competence.items():
        for _, donnees_acs in acs_associes.items():
            criteres_list = donnees_acs['criteres'] 
            
            for critere in criteres_list:
                id_critere = critere.get_id_critere()
                
                notes_criteres[id_critere] = {}
                for membre in membres_groupe:
                    note = ObtenirCritere.get_one(
                        membre.get_id_etudiant(),
                        num_evaluation,
                        id_critere
                    )
                    notes_criteres[id_critere][membre.get_id_etudiant()] = note

                if groupe_etudiant:
                    note_groupe = ObtenirCritereGroupe.get_one(
                        groupe_etudiant.get_id_groupe(),
                        num_evaluation,
                        id_critere
                    )
                    notes_criteres_groupe[id_critere] = note_groupe

    notes_livrables = {}
    notes_livrables_groupe = {}
    
    if formulaire_evaluation.livrables:
        for livrable in formulaire_evaluation.livrables:
            id_livrable = livrable.get_id_livrable()
            notes_livrables[id_livrable] = {}
            for membre in membres_groupe:
                note = ObtenirLivrable.get_one(membre.get_id_etudiant(), id_livrable)
                notes_livrables[id_livrable][membre.get_id_etudiant()] = note
            
            if groupe_etudiant and livrable.get_mode_evaluation() in ['groupe', 'mixte']:
                note_groupe = ObtenirLivrableGroupe.get_one(groupe_etudiant.get_id_groupe(), id_livrable)
                notes_livrables_groupe[id_livrable] = note_groupe

    notes_bonus = {}
    notes_bonus_groupe = {}
    
    if formulaire_evaluation.bonus:
        for bonus in formulaire_evaluation.bonus:
            id_bonus = bonus.get_id_bonus()
            notes_bonus[id_bonus] = {}
            for membre in membres_groupe:
                note = ObtenirBonus.get_one(membre.get_id_etudiant(), id_bonus)
                notes_bonus[id_bonus][membre.get_id_etudiant()] = note
                
            if groupe_etudiant and bonus.get_mode_evaluation() in ['groupe', 'mixte']:
                note_groupe = ObtenirBonusGroupe.get_one(groupe_etudiant.get_id_groupe(), id_bonus)
                notes_bonus_groupe[id_bonus] = note_groupe

    donnees_globales = {}
    
    for membre in membres_groupe:
        m_id = membre.get_id_etudiant()
        note_finale = formulaire_evaluation.note_finale_etudiant(m_id)
        
        donnees_globales[m_id] = {
            "note_finale": note_finale,
            "auto_eval": formulaire_evaluation.note_auto_eval(m_id)
        }

    total_bareme_brut = formulaire_evaluation.get_total_absolu()
    
    return render_template(
        "etudiant/evaluations/bareme_evaluation.html",
        formulaire_evaluation=formulaire_evaluation,
        evaluation=evaluation,
        etudiant=etudiant,
        groupe=groupe_etudiant,
        membres_groupe=membres_groupe,
        id_etudiant=id_etudiant,
        title="Barème",
        subtitle=evaluation.get_nom_evaluation(),
        vue_associee=vue_associee,
        notes_criteres=notes_criteres,
        notes_criteres_groupe=notes_criteres_groupe,
        notes_livrables=notes_livrables,
        notes_livrables_groupe=notes_livrables_groupe,
        notes_bonus=notes_bonus,
        notes_bonus_groupe=notes_bonus_groupe,
        donnees_globales=donnees_globales,
        total_bareme=total_bareme_brut,
        ObtenirCritere=ObtenirCritere,
    )

@app.route("/etudiant/<int:id_etudiant>/<string:vue_associee>/bareme-apercu/<int:num_evaluation>")
def bareme_apercu(num_evaluation, id_etudiant, vue_associee):
    evaluation = Evaluation.get_one(num_evaluation)
    if not evaluation:
        flash("Évaluation introuvable", "error")
        return redirect(url_for("main_page"))

    etudiant = Etudiant.get_one(id_etudiant)
    if not etudiant:
        flash("Étudiant introuvable", "error")
        return redirect(url_for("main_page"))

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


@app.route("/etudiant/<int:id_etudiant>/<string:vue_associee>/evaluation/<int:num_evaluation>/critere/<int:id_critere>/feedback")
def consulter_feedback_critere(vue_associee, id_critere, id_etudiant, num_evaluation):

    etudiant = Etudiant.get_one(id_etudiant)
    print(num_evaluation)
    print(id_critere)
    critere = Critere.get_one(num_evaluation, id_critere)

    print(critere)
    evaluation = Evaluation.get_one(num_evaluation)

    return render_template("etudiant/evaluations/consulter_feedback_critere.html",
                           vue_associe=vue_associee,
                           etudiant=etudiant, critere=critere,
                           evaluation=evaluation,
                           ObtenirCritere=ObtenirCritere)