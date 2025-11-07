from EvalO.app import db, app
from EvalO.model.etudiant import Etudiant
from EvalO.model.ressource import Ressource
from EvalO.model.competence import Competence
from EvalO.model.evaluation import Evaluation
from EvalO.model.recevoir import Recevoir
from EvalO.model.posseder import Posseder

def test_etudiant_init():
    etu = Etudiant('Cricri', 'DAL', 3)
    assert etu.nom_etudiant == 'Cricri'
    assert etu.prenom_etudiant == 'DAL'
    assert etu.annee_but == 3

def test_etudiant_repr(testapp): 
    with testapp.app_context():
        etu = db.session.get(Etudiant, 1)
        assert repr(etu) == "<Etudiant Doe John de la promotion 2>"

def test_moyenne_generale(testapp):
    with testapp.app_context():
        etu = Etudiant("Dupont", "Jean", 2025)
        db.session.add(etu)
        db.session.commit()

        comp1 = Competence.query.filter_by(nom_competence="Prog1").first()
        comp2 = Competence.query.filter_by(nom_competence="Prog2").first()

        res1 = Ressource("Algo1", 2025, est_sae=False, est_en_groupe=False, semsestre_ressource=False)
        res2 = Ressource("Algo2", 2025, est_sae=False, est_en_groupe=False, semsestre_ressource=False)
        db.session.add_all([res1, res2])
        db.session.commit()

        poss1 = Posseder(res1.id_ressource, comp1.get_num_competence(), coeff_ressource=1)
        poss2 = Posseder(res2.id_ressource, comp2.get_num_competence(), coeff_ressource=1)
        db.session.add_all([poss1, poss2])
        db.session.commit()

        res1.relation_posseder = [poss1]
        res2.relation_posseder = [poss2]

        eval1 = Evaluation("Eval1", "Desc1", "2025-01-01", coef_evaluation=1, git_demande=False, id_ressource=res1.id_ressource)
        eval2 = Evaluation("Eval2", "Desc2", "2025-01-02", coef_evaluation=1, git_demande=False, id_ressource=res2.id_ressource)
        db.session.add_all([eval1, eval2])
        db.session.commit()

        r1 = Recevoir(etu.id_etudiant, eval1.num_evaluation, note_finale=10)
        r2 = Recevoir(etu.id_etudiant, eval2.num_evaluation, note_finale=14)
        etu.relation_recevoir = [r1, r2]
        db.session.add_all([r1, r2])
        db.session.commit()

        etu.get_notes_evaluations_ressource = lambda id_r: {eval1: 10} if id_r == res1.id_ressource else ({eval2: 14} if id_r == res2.id_ressource else {})
        etu.moyenne_competence = lambda comp: sum(etu.get_notes_evaluations_ressource(comp.get_ressources()[0].id_ressource).values()) / len(etu.get_notes_evaluations_ressource(comp.get_ressources()[0].id_ressource))

        assert etu.moyenne_generale() == 12

def test_moyenne_ressource():
    etu = Etudiant("Dupont", "Jean", 2025)

    # Ressource
    res = Ressource("Algo", 2025, est_sae=False, est_en_groupe=False, semsestre_ressource=False)
    res.id_ressource = 1

    # Évaluations
    eval1 = Evaluation("Eval1", "Desc1", "2025-01-01", coef_evaluation=2, git_demande=False, id_ressource=res.id_ressource)
    eval2 = Evaluation("Eval2", "Desc2", "2025-01-02", coef_evaluation=3, git_demande=False, id_ressource=res.id_ressource)

    # Notes
    r1 = Recevoir(1, eval1.num_evaluation, note_finale=10)
    r2 = Recevoir(1, eval2.num_evaluation, note_finale=14)
    etu.relation_recevoir = [r1, r2]

    # Lambda corrigée pour accepter exclude_evaluation
    etu.get_notes_evaluations_ressource = lambda id_r, exclude_evaluation=None: {eval1: 10, eval2: 14} if id_r == res.id_ressource else {}

    # Moyenne pondérée = (10*2 + 14*3) / (2+3) = 12.4
    assert etu.moyenne_ressource(res) == 12.4


def test_moyenne_competence():
    etu = Etudiant("Dupont", "Jean", 2025)

    # Ressource
    res = Ressource("Algo", 2025, est_sae=False, est_en_groupe=False, semsestre_ressource=False)
    res.id_ressource = 1

    # Posseder
    poss = Posseder(id_ressource=res.id_ressource, num_competence=1, coeff_ressource=2)
    res.relation_posseder = [poss]

    # Définir get_coef_ressource pour la ressource factice
    res.get_coef_ressource = lambda num_comp: 2 if num_comp == 1 else 0

    # Compétence
    comp = Competence("Programmation")
    comp.get_ressources = lambda: [res]
    comp.num_competence = 1  # obligatoire
    comp.relation_posseder = [poss]

    # Note
    eval1 = Evaluation("Eval1", "Desc1", "2025-01-01", coef_evaluation=1, git_demande=False, id_ressource=res.id_ressource)
    r1 = Recevoir(1, eval1.num_evaluation, note_finale=15)
    etu.relation_recevoir = [r1]

    # get_notes_evaluations_ressource doit accepter exclude_evaluation
    etu.get_notes_evaluations_ressource = lambda id_r, exclude_evaluation=None: {eval1: 15} if id_r == res.id_ressource else {}

    assert etu.moyenne_competence(comp) == 15



def test_evolution_moyenne_competence_neg_nulle_pos(testapp):
    with testapp.app_context():
        # --- Nettoyage ---
        db.session.query(Recevoir).delete()
        db.session.query(Evaluation).delete()
        db.session.query(Posseder).delete()
        db.session.query(Ressource).delete()
        db.session.query(Competence).delete()
        db.session.commit()

        etu = Etudiant("Dupont", "Jean", 2025)
        db.session.add(etu)
        db.session.commit()

        comp_baisse = Competence("Communication")
        comp_stable = Competence("Gérer un projet")
        comp_hausse = Competence("Développer une application")
        db.session.add_all([comp_baisse, comp_stable, comp_hausse])
        db.session.commit()

        res_com = Ressource("R1-Communication", 2025, est_sae=False, est_en_groupe=False, semsestre_ressource=1)
        res_management = Ressource("R2-Management", 2025, est_sae=False, est_en_groupe=False, semsestre_ressource=1)
        res_dev_web = Ressource("R3-Dev Web", 2025, est_sae=False, est_en_groupe=False, semsestre_ressource=1)
        db.session.add_all([res_com, res_management, res_dev_web])
        db.session.commit()

        db.session.add_all([
            Posseder(res_com.get_id_ressource(), comp_baisse.get_num_competence(), coeff_ressource=1),
            Posseder(res_management.get_id_ressource(), comp_stable.get_num_competence(), coeff_ressource=1),
            Posseder(res_dev_web.get_id_ressource(), comp_hausse.get_num_competence(), coeff_ressource=1)
        ])
        db.session.commit()

        eval_com_1 = Evaluation("Com_Avant_1", "Expression orale", "2025-01-01", 1, False, res_com.get_id_ressource())
        eval_com_2 = Evaluation("Com_Avant_2", "Travail d’équipe", "2025-01-15", 1, False, res_com.get_id_ressource())
        eval_com_apres = Evaluation("Com_Apres", "Présentation finale", "2025-02-01", 1, False, res_com.get_id_ressource())

        eval_gest = Evaluation("Gest_Stable", "Organisation", "2025-01-20", 1, False, res_management.get_id_ressource())

        eval_prog_1 = Evaluation("Prog_Avant_1", "TP boucles", "2025-01-05", 1, False, res_dev_web.get_id_ressource())
        eval_prog_2 = Evaluation("Prog_Avant_2", "TP conditions", "2025-01-15", 1, False, res_dev_web.get_id_ressource())
        eval_prog_apres = Evaluation("Prog_Apres", "Projet final", "2025-02-01", 1, False, res_dev_web.get_id_ressource())

        db.session.add_all([
            eval_com_1, eval_com_2, eval_com_apres,
            eval_gest,
            eval_prog_1, eval_prog_2, eval_prog_apres
        ])
        db.session.commit()

        db.session.add_all([
            # Communication (diminnution de la moyenne)
            Recevoir(etu.get_id_etudiant(), eval_com_1.get_num_evaluation(), 20),
            Recevoir(etu.get_id_etudiant(), eval_com_2.get_num_evaluation(), 20),
            Recevoir(etu.get_id_etudiant(), eval_com_apres.get_num_evaluation(), 10),

            # Gestion (même moyenne)
            Recevoir(etu.get_id_etudiant(), eval_gest.get_num_evaluation(), 12),

            # Développer (augmentation de la moyenne)
            Recevoir(etu.get_id_etudiant(), eval_prog_1.get_num_evaluation(), 8),
            Recevoir(etu.get_id_etudiant(), eval_prog_2.get_num_evaluation(), 12),
            Recevoir(etu.get_id_etudiant(), eval_prog_apres.get_num_evaluation(), 18)
        ])
        db.session.commit()

        evol_com = etu.evolution_moyenne_competence(eval_com_apres)
        evol_gest = etu.evolution_moyenne_competence(eval_gest)
        evol_prog = etu.evolution_moyenne_competence(eval_prog_apres)

        evolution = {**evol_com, **evol_gest, **evol_prog}

        assert comp_baisse in evolution and evolution[comp_baisse] < 0.0
        assert comp_stable in evolution and evolution[comp_stable] == 0.0
        assert comp_hausse in evolution and evolution[comp_hausse] > 0.0