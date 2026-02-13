# from EvalO.app import db
# from EvalO.model import Groupe, Evaluation, Ressource
# from EvalO.model.appartenir import Appartenir
# from datetime import date


# def test_appartenir_init():
#     appart = Appartenir(1, 2)
#     assert appart.id_etudiant == 1
#     assert appart.id_groupe == 2


# def test_appartenir_get_id_etudiant():
#     appart = Appartenir(3, 4)
#     assert appart.get_id_etudiant() == 3


# def test_appartenir_repr():
#     appart = Appartenir(5, 6)
#     assert repr(appart) == "<Appartenance Etudiant 5 au Groupe 6>"


# def test_appartenir_db(testapp):
#     with testapp.app_context():
#         ressource = Ressource(
#             nom_ressource="R1",
#             promo_cible=2025,
#             est_sae=False,
#             est_en_groupe=False,
#             semsestre_ressource=1
#         )
#         db.session.add(ressource)
#         db.session.commit()

#         evalo = Evaluation(
#             nom_evaluation="Eval 1",
#             description_evaluation="Desc 1",
#             date_creation=date(2025, 12, 17),
#             coef_evaluation=1.0,
#             git_demande=False,
#             id_ressource=ressource.get_id_ressource()
#         )
#         db.session.add(evalo)
#         db.session.commit()

#         groupe = Groupe(
#             nom_groupe="G1",
#             nb_etu_max_groupe=3,
#             num_evaluation=evalo.get_num_evaluation()
#         )
#         db.session.add(groupe)
#         db.session.commit()

#         appart = Appartenir(id_etudiant=1, id_groupe=groupe.get_id_groupe())
#         db.session.add(appart)
#         db.session.commit()

#         found = db.session.query(Appartenir).first()
#         assert found is not None
#         assert found.get_id_etudiant() == 1
#         assert found.get_id_groupe() == groupe.get_id_groupe()