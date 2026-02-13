# from datetime import date

# from EvalO.app import db
# from EvalO.model import Ressource, Evaluation
# from EvalO.model.bonus import Bonus


# def test_bonus_init(testapp):
#     with testapp.app_context():
#         b = Bonus(1, "Desc Bonus", 10.0, 1, "individuel")

#         assert b.get_description_bonus() == "Desc Bonus"
#         assert b.get_bareme_bonus() == 10.0
#         assert b.get_num_evaluation() == 1
#         assert isinstance(b.get_id_bonus(), int)


# def test_bonus_repr(testapp):
#     with testapp.app_context():
#         b = Bonus(1, "Bonus Test", 10.0, 1, "groupe")
#         assert repr(b) == "<Bonus Bonus Test>"


# def test_bonus_db(testapp):
#     with testapp.app_context():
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

#         b = Bonus(1, "DB Test Bonus", 5.0, evalo.get_num_evaluation(), "mixte")
#         b.add()
#         db.session.commit()

#         found = db.session.query(Bonus).first()
#         assert found is not None
#         assert found.get_description_bonus() == "DB Test Bonus"
#         assert found.get_bareme_bonus() == 5.0
#         assert found.get_num_evaluation() == 1
#         assert isinstance(found.get_id_bonus(), int)
