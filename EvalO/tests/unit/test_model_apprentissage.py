# from datetime import date

# from EvalO.app import db
# from EvalO.model import Competence, Critere, Evaluation, Ressource
# from EvalO.model.apprentissage import Apprentissage

# def test_apprentissage_init():
#     a = Apprentissage("AC1.01", "Boucles", 1)
#     assert a.get_description_apprentissage() == "Boucles"
#     assert a.get_num_competence() == 1

# def test_apprentissage_repr():
#     a = Apprentissage("AC1.01", "Boucles", 1)
#     a.set_num_apprentissage("AC5.04")
#     assert repr(a) == "<Apprentissage (AC5.04) Boucles>"

# def test_getters():
#     a = Apprentissage("AC2.03", "Boucles", 5)
#     a.set_num_apprentissage("AC4.01")
#     assert a.get_num_competence() == 5
#     assert a.get_num_apprentissage() == "AC4.01"

# def test_ajouter_retirer_critere(testapp):
#     with testapp.app_context():
#         a = Apprentissage("AC3.01", "Boucles", 1)
#         a.add()
#         db.session.commit()

#         ressource = Ressource(
#             nom_ressource="R1",
#             promo_cible=2025,
#             est_sae=False,
#             est_en_groupe=False,
#             semsestre_ressource=1
#         )
#         ressource.add()
#         db.session.commit()

#         evalo = Evaluation(
#             nom_evaluation="Eval 1",
#             description_evaluation="Desc 1",
#             date_creation=date(2025, 12, 17),
#             coef_evaluation=1.0,
#             git_demande=False,
#             id_ressource=ressource.get_id_ressource()
#         )
#         evalo.add()
#         db.session.commit()

#         c1 = Critere(
#             id_critere=1,
#             nom_critere="Crit 1",
#             bareme_critere=10,
#             num_apprentissage=a.get_num_apprentissage(),
#             num_evaluation=1,
#             mode_evaluation="individuel"
#         )

#         c2 = Critere(
#             id_critere=2,
#             nom_critere="Crit 2",
#             bareme_critere=5,
#             num_apprentissage=a.get_num_apprentissage(),
#             num_evaluation=1,
#             mode_evaluation="groupe"
#         )

#         a.ajouter_critere(c1)
#         a.ajouter_critere(c2)
#         assert len(a.get_relation_critere()) == 2
#         assert a.get_relation_critere()[0] is c1

#         a.retirer_critere(0)
#         assert len(a.get_relation_critere()) == 1
#         assert a.get_relation_critere()[0] is c2

# def test_apprentissage_db(testapp):
#     with testapp.app_context():
#         competence=Competence("Comp test")
#         db.session.add(competence)
#         db.session.commit()
#         a = Apprentissage("AC1.01", "Test DB", competence.get_num_competence())
#         db.session.add(a)
#         db.session.commit()

#         found = db.session.query(Apprentissage).first()
#         assert found is not None
#         assert found.get_description_apprentissage() == "Test DB"
#         assert found.get_num_competence() == 3