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

        # --- Étudiant ---
        etu = Etudiant("Dupont", "Jean", 2025)
        db.session.add(etu)
        db.session.commit()

        # --- Compétences ---
        c1 = Competence("Comp1")  # baisse
        c2 = Competence("Comp2")  # nulle
        c3 = Competence("Comp3")  # hausse
        db.session.add_all([c1, c2, c3])
        db.session.commit()
        c1.num_competence, c2.num_competence, c3.num_competence = 1, 2, 3

        # --- Ressources ---
        r1 = Ressource("Ress1", 2025, est_sae=False, est_en_groupe=False, semsestre_ressource=1)
        r2 = Ressource("Ress2", 2025, est_sae=False, est_en_groupe=False, semsestre_ressource=1)
        r3 = Ressource("Ress3", 2025, est_sae=False, est_en_groupe=False, semsestre_ressource=1)
        db.session.add_all([r1, r2, r3])
        db.session.commit()

        # --- Liaison Ressource ↔ Compétence ---
        db.session.add_all([
            Posseder(r1.id_ressource, c1.num_competence, coeff_ressource=1),
            Posseder(r2.id_ressource, c2.num_competence, coeff_ressource=1),
            Posseder(r3.id_ressource, c3.num_competence, coeff_ressource=1)
        ])
        db.session.commit()

        # --- Évaluations ---
        e1a1 = Evaluation("Eval1a1", "Desc", "2025-01-01", 1, False, r1.id_ressource)
        e1a2 = Evaluation("Eval1a2", "Desc", "2025-01-15", 1, False, r1.id_ressource)
        e2a = Evaluation("Eval2a", "Desc", "2025-01-01", 1, False, r2.id_ressource)
        e3a1 = Evaluation("Eval3a1", "Desc", "2025-01-01", 1, False, r3.id_ressource)
        e3a2 = Evaluation("Eval3a2", "Desc", "2025-01-15", 1, False, r3.id_ressource)
        e1b = Evaluation("Eval1b", "Desc", "2025-02-01", 1, False, r1.id_ressource)
        e3b = Evaluation("Eval3b", "Desc", "2025-02-01", 1, False, r3.id_ressource)
        db.session.add_all([e1a1, e1a2, e2a, e3a1, e3a2, e1b, e3b])
        db.session.commit()

        # --- Notes ---
        # On crée un dictionnaire {id_ressource: {num_evaluation: note}}
        notes_par_ressource = {
            r1.id_ressource: {
                e1a1.num_evaluation: 20,
                e1a2.num_evaluation: 20,
                e1b.num_evaluation: 10
            },
            r2.id_ressource: {
                e2a.num_evaluation: 12
            },
            r3.id_ressource: {
                e3a1.num_evaluation: 8,
                e3a2.num_evaluation: 12,
                e3b.num_evaluation: 18
            }
        }

        # --- Recevoir ---
        for id_r, evals in notes_par_ressource.items():
            for num_eval, note in evals.items():
                db.session.add(Recevoir(etu.id_etudiant, num_eval, note))
        db.session.commit()

        # --- Lambda pour get_notes_evaluations_ressource ---
        def get_notes(id_r, exclude_evaluation=None):
            notes = {}
            for num_eval, note in notes_par_ressource.get(id_r, {}).items():
                if exclude_evaluation is None or num_eval != exclude_evaluation.num_evaluation:
                    # On crée un objet Evaluation fictif avec seulement num_evaluation et id_ressource
                    eval_obj = next(e for e in [e1a1, e1a2, e2a, e3a1, e3a2, e1b, e3b] if e.num_evaluation == num_eval)
                    notes[eval_obj] = note
            return notes

        etu.get_notes_evaluations_ressource = get_notes

        # --- Calcul évolution ---
        evolution_c1 = etu.evolution_moyenne_competence(e1b)
        print(evolution_c1)
        evolution_c3 = etu.evolution_moyenne_competence(e3b)
        print(evolution_c3)

        # --- Assertions ---
        assert c1 in evolution_c1 and evolution_c1[c1] < 0.0
        assert c2 in evolution_c1 and evolution_c1[c2] == 0.0
        assert c3 in evolution_c3 and evolution_c3[c3] > 0.0


















