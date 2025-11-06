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

def test_moyenne_ressource():
    # Étudiant
    etu = Etudiant("Dupont", "Jean", 2025)

    # Ressource
    res = Ressource("Algo", 2025, est_sae=False, est_en_groupe=False, semsestre_ressource=False)
    res.id_ressource = 1

    # Évaluations associées
    eval1 = Evaluation("Eval1", "Desc1", "2025-01-01", coef_evaluation=2, git_demande=False, ressource=res.id_ressource)
    eval2 = Evaluation("Eval2", "Desc2", "2025-01-02", coef_evaluation=3, git_demande=False, ressource=res.id_ressource)

    # Notes reçues
    r1 = Recevoir(1, eval1.num_evaluation, note_finale=10)
    r2 = Recevoir(1, eval2.num_evaluation, note_finale=14)
    etu.relation_recevoir = [r1, r2]

    # Méthode simulée pour renvoyer les notes
    etu.get_notes_evaluations_ressource = lambda id_r: {eval1: 10, eval2: 14} if id_r==res.id_ressource else {}

    # Moyenne pondérée = (10*2 + 14*3) / (2+3) = 12.4
    assert etu.moyenne_ressource(res) == 12.4


def test_moyenne_competence():
    etu = Etudiant("Dupont", "Jean", 2025)

    # Ressource
    res = Ressource("Algo", 2025, est_sae=False, est_en_groupe=False, semsestre_ressource=False)
    res.id_ressource = 1

    # Compétence
    comp = Competence("Programmation")
    comp.get_ressources = lambda: [res]
    comp.get_num_competence = lambda: 1

    # Posseder pour coefficient
    poss = Posseder(id_ressource=res.id_ressource, num_competence=1, coeff_ressource=2)
    comp.relation_posseder = [poss]
    res.relation_posseder = [poss]

    # Évaluation et note
    eval1 = Evaluation("Eval1", "Desc1", "2025-01-01", coef_evaluation=1, git_demande=False, ressource=res.id_ressource)
    r1 = Recevoir(1, eval1.num_evaluation, note_finale=15)
    etu.relation_recevoir = [r1]

    etu.get_notes_evaluations_ressource = lambda id_r: {eval1: 15} if id_r==res.id_ressource else {}

    # Moyenne compétence = 15 * 2 / 2 = 15
    assert etu.moyenne_competence(comp) == 15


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

        eval1 = Evaluation("Eval1", "Desc1", "2025-01-01", coef_evaluation=1, git_demande=False, ressource=res1.id_ressource)
        eval2 = Evaluation("Eval2", "Desc2", "2025-01-02", coef_evaluation=1, git_demande=False, ressource=res2.id_ressource)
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




