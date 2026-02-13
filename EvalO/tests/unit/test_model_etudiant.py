# from datetime import date

# import pytest
# from EvalO.app import db
# from EvalO.model.etudiant import Etudiant
# from EvalO.model.competence import Competence
# from EvalO.model.ressource import Ressource
# from EvalO.model.posseder import Posseder
# from EvalO.model.evaluation import Evaluation
# from EvalO.model.recevoir import Recevoir

# @pytest.fixture(scope='function')
# def testapp():
#     from EvalO.app import app  # adapte selon ton app.py
#     app.config['TESTING'] = True
#     with app.app_context():
#         db.create_all()
#         yield app
#         db.session.remove()
#         db.drop_all()


# def make_etu(name="Doe", first="John", year=2025, password="1234"):
#     etu = Etudiant(name, first, year, password)
#     etu.add()
#     db.session.commit()
#     return etu


# def make_competence(name="Prog"):
#     comp = Competence(name)
#     comp.add()
#     db.session.commit()
#     return comp


# def make_ressource(name="Algo", year=2025, est_sae=False, est_en_groupe=False, semsestre=False):
#     res = Ressource(name, year, est_sae, est_en_groupe, semsestre)
#     res.add()
#     db.session.commit()
#     return res


# def make_eval(name, res, coef=1, git_demande=False):
#     ev = Evaluation(name, "Desc", date(2025, 1, 1), coef_evaluation=coef, git_demande=git_demande, id_ressource=res.id_ressource)
#     ev.add()
#     db.session.commit()
#     return ev


# def make_recevoir(etu, evaluation, note):
#     r = Recevoir(etu.id_etudiant, evaluation.num_evaluation, note_finale=note)
#     r.add()
#     db.session.commit()
#     return r


# def test_etudiant_repr_getters(testapp):
#     with testapp.app_context():
#         etu = make_etu()
#         assert repr(etu) == f"<Etudiant Doe John de la promotion 2025>"
#         assert etu.get_nom_etudiant() == "Doe"
#         assert etu.get_prenom_etudiant() == "John"
#         assert etu.get_annee_but() == 2025


# def test_moyenne_ressource_none(testapp):
#     with testapp.app_context():
#         etu = make_etu()
#         res = make_ressource()
#         # Pas de notes, doit retourner None
#         assert etu.moyenne_ressource(res) is None


# def test_moyenne_competence_none(testapp):
#     with testapp.app_context():
#         etu = make_etu()
#         comp = make_competence()
#         # Ressources vides -> moyenne None
#         comp.get_ressources = lambda: []
#         assert etu.moyenne_competence(comp) is None


# def test_get_notes_evaluations_ressource_exclude(testapp):
#     with testapp.app_context():
#         etu = make_etu()
#         res = make_ressource()
#         ev1 = make_eval("Eval1", res)
#         r1 = make_recevoir(etu, ev1, 10)
#         etu.set_relation_recevoir([r1])

#         # exclure l'évaluation
#         notes = etu.get_notes_evaluations_ressource(res.get_id_ressource(), nouvelle_evaluation=ev1)
#         assert notes == {}


# def test_moyenne_ressource_et_competence_reelle(testapp):
#     with testapp.app_context():
#         etu = make_etu()
#         comp = make_competence()
#         res = make_ressource()
#         poss = Posseder(res.get_id_ressource(), comp.get_num_competence(), coeff_ressource=1)
#         poss.add()
#         db.session.commit()
#         comp.get_ressources = lambda: [res]
#         res.get_coef_ressource = lambda num_comp: 1

#         ev1 = make_eval("Eval1", res)
#         r1 = make_recevoir(etu, ev1, 10)
#         etu.set_relation_recevoir([r1])

#         assert etu.get_notes_evaluations_ressource(res.id_ressource) == {ev1: 10}
#         assert etu.moyenne_ressource(res) == 10.0
#         assert etu.moyenne_competence(comp) == 10.0


# def test_moyennes_competences_reelle(testapp):
#     with testapp.app_context():
#         etu = make_etu()
#         comp = make_competence()
#         ev1 = make_eval("E1", make_ressource(), coef=2)
#         ev2 = make_eval("E2", make_ressource(), coef=1)
#         evaluations = {comp: {ev1: 10, ev2: 16}}
#         res = etu.moyennes_competences(evaluations)
#         assert res[comp] == 12.0  # (10*2 +16*1)/3


# def test_evolution_moyenne_competence_reelle(testapp):
#     with testapp.app_context():
#         etu = make_etu()
#         comp = make_competence()
#         res = make_ressource()
#         ev = make_eval("Eval1", res)
#         r = make_recevoir(etu, ev, 10)
#         etu.set_relation_recevoir([r])

#         ev.get_relation_ressource = lambda: res
#         res.get_competences = lambda: [comp]

#         evo = etu.evolution_moyenne_competence(ev)
#         assert comp in evo
#         assert evo[comp] == 0.0


# def test_moyenne_generale_et_rang_reel(testapp):
#     with testapp.app_context():
#         etu1 = make_etu("Dupont", "Jean")
#         etu2 = make_etu("Martin", "Paul")
#         comp = make_competence()
#         res = make_ressource()
#         poss = Posseder(res.id_ressource, comp.get_num_competence(), coeff_ressource=1)
#         poss.add()
#         db.session.commit()
#         comp.get_ressources = lambda: [res]
#         res.get_coef_ressource = lambda num_comp: 1

#         ev1 = make_eval("Eval1", res)
#         r1 = make_recevoir(etu1, ev1, 12)
#         r2 = make_recevoir(etu2, ev1, 14)
#         etu1.set_relation_recevoir([r1])
#         etu2.set_relation_recevoir([r2])

#         assert etu1.moyenne_generale() == 12.0
#         assert etu2.moyenne_generale() == 14.0
#         assert etu1.rang_competence(comp) == 2
#         assert etu2.rang_competence(comp) == 1
