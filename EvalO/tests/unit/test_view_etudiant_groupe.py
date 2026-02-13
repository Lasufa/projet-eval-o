# from datetime import date
# from unittest.mock import patch, MagicMock
# from EvalO.app import db
# from EvalO.model.ressource import Ressource
# from EvalO.views.etudiant import groupe
# from EvalO.views.etudiant.groupe import rejoindre_groupe, creer_groupe, eraser_groupe

# from EvalO.model import (
#     Etudiant, Evaluation, Appartenir, Groupe,
# )


# def creer_evaluation_test():
#     etu = Etudiant.query.first()
#     res = Ressource("RTest", 2025, False, False, 1)
#     db.session.add(res)
#     db.session.commit()

#     eva = Evaluation(
#         nom_evaluation="Eval test",
#         description_evaluation="Desc",
#         date_creation=date(2026, 1, 1),
#         coef_evaluation=1.0,
#         git_demande=False,
#         id_ressource=res.get_id_ressource(),
#     )
#     db.session.add(eva)
#     db.session.commit()
#     return etu, eva


# def test_creer_groupe_succes(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         with testapp.test_request_context():
#             response = creer_groupe.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=eva.get_num_evaluation(),
#             )
#         assert response.status_code == 302

#         # Vérifie que le groupe a bien été créé
#         grp = Groupe.query.filter_by(num_evaluation=eva.get_num_evaluation()).first()
#         assert grp is not None
#         assert etu.get_prenom_etudiant() in grp.get_nom_groupe()

#         # Vérifie que l'appartenance a bien été créée
#         app = Appartenir.query.filter_by(
#             id_etudiant=etu.get_id_etudiant(),
#             id_groupe=grp.get_id_groupe(),
#         ).first()
#         assert app is not None


# def test_creer_groupe_deja_membre(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         # Créer un groupe existant avec l'étudiant dedans
#         grp = Groupe(etu.get_prenom_etudiant(), 4, eva.get_num_evaluation())
#         db.session.add(grp)
#         db.session.commit()

#         app = Appartenir(etu.get_id_etudiant(), grp.get_id_groupe())
#         db.session.add(app)
#         db.session.commit()

#         with testapp.test_request_context():
#             response = creer_groupe.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=eva.get_num_evaluation(),
#             )
#         assert response.status_code == 302

#         # Vérifie qu'aucun nouveau groupe n'a été créé
#         count = Groupe.query.filter_by(num_evaluation=eva.get_num_evaluation()).count()
#         assert count == 1


# def test_creer_groupe_exception(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         with testapp.test_request_context():
#             with patch.object(Groupe, "add", side_effect=Exception("erreur DB")):
#                 response = creer_groupe.__wrapped__(
#                     id_etudiant=etu.get_id_etudiant(),
#                     num_evaluation=eva.get_num_evaluation(),
#                 )
#         assert response.status_code == 302

#         # Vérifie qu'aucun groupe n'a été créé
#         count = Groupe.query.filter_by(num_evaluation=eva.get_num_evaluation()).count()
#         assert count == 0


# # ────────────────────────────────────────────
# # Tests rejoindre_groupe
# # ────────────────────────────────────────────

# def test_rejoindre_groupe_get(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         with testapp.test_request_context():
#             response = rejoindre_groupe.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=eva.get_num_evaluation(),
#             )
#         assert "Rejoindre un groupe" in str(response)


# def _mock_form(id_groupe):
#     mock = MagicMock()
#     mock.validate_on_submit.return_value = True
#     mock.get_nom_groupe.return_value = id_groupe
#     return mock


# def test_rejoindre_groupe_mauvaise_evaluation(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         # Créer une 2e évaluation avec un groupe
#         eva2 = Evaluation(
#             nom_evaluation="Autre eval",
#             description_evaluation="Desc",
#             date_creation=date(2026, 1, 1),
#             coef_evaluation=1.0,
#             git_demande=False,
#             id_ressource=eva.get_ressource().get_id_ressource(),
#         )
#         db.session.add(eva2)
#         db.session.commit()

#         grp = Groupe("AutreGroupe", 4, eva2.get_num_evaluation())
#         db.session.add(grp)
#         db.session.commit()

#         form_mock = _mock_form(grp.get_id_groupe())

#         with testapp.test_request_context():
#             with patch("EvalO.views.etudiant.groupe.RejoindreUnGroupeForm", return_value=form_mock):
#                 response = rejoindre_groupe.__wrapped__(
#                     id_etudiant=etu.get_id_etudiant(),
#                     num_evaluation=eva.get_num_evaluation(),
#                 )
#         assert response.status_code == 302


# def test_rejoindre_groupe_deja_membre(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         grp = Groupe("MonGroupe", 4, eva.get_num_evaluation())
#         db.session.add(grp)
#         db.session.commit()

#         app = Appartenir(etu.get_id_etudiant(), grp.get_id_groupe())
#         db.session.add(app)
#         db.session.commit()

#         form_mock = _mock_form(grp.get_id_groupe())

#         with testapp.test_request_context():
#             with patch("EvalO.views.etudiant.groupe.RejoindreUnGroupeForm", return_value=form_mock):
#                 response = rejoindre_groupe.__wrapped__(
#                     id_etudiant=etu.get_id_etudiant(),
#                     num_evaluation=eva.get_num_evaluation(),
#                 )
#         assert response.status_code == 302


# def test_rejoindre_groupe_plein(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         # Groupe de 1 place, déjà occupé par un autre étudiant
#         grp = Groupe("GroupePlein", 1, eva.get_num_evaluation())
#         db.session.add(grp)
#         db.session.commit()

#         autre_etu = Etudiant("Autre", "Etu", 2, "1234")
#         db.session.add(autre_etu)
#         db.session.commit()

#         app = Appartenir(autre_etu.get_id_etudiant(), grp.get_id_groupe())
#         db.session.add(app)
#         db.session.commit()

#         form_mock = _mock_form(grp.get_id_groupe())

#         with testapp.test_request_context():
#             with patch("EvalO.views.etudiant.groupe.RejoindreUnGroupeForm", return_value=form_mock):
#                 response = rejoindre_groupe.__wrapped__(
#                     id_etudiant=etu.get_id_etudiant(),
#                     num_evaluation=eva.get_num_evaluation(),
#                 )
#         assert response.status_code == 302


# def test_rejoindre_groupe_succes(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         grp = Groupe("Alice", 4, eva.get_num_evaluation())
#         db.session.add(grp)
#         db.session.commit()

#         form_mock = _mock_form(grp.get_id_groupe())

#         with testapp.test_request_context():
#             with patch("EvalO.views.etudiant.groupe.RejoindreUnGroupeForm", return_value=form_mock):
#                 response = rejoindre_groupe.__wrapped__(
#                     id_etudiant=etu.get_id_etudiant(),
#                     num_evaluation=eva.get_num_evaluation(),
#                 )
#         assert response.status_code == 302

#         # Vérifie l'appartenance
#         app = Appartenir.query.filter_by(
#             id_etudiant=etu.get_id_etudiant(),
#             id_groupe=grp.get_id_groupe(),
#         ).first()
#         assert app is not None

#         # Vérifie que le prénom a été ajouté au nom du groupe
#         grp_maj = Groupe.query.get(grp.get_id_groupe())
#         assert etu.get_prenom_etudiant() in grp_maj.get_nom_groupe()


# def test_rejoindre_groupe_exception(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         grp = Groupe("GroupeErr", 4, eva.get_num_evaluation())
#         db.session.add(grp)
#         db.session.commit()

#         form_mock = _mock_form(grp.get_id_groupe())

#         with testapp.test_request_context():
#             with patch("EvalO.views.etudiant.groupe.RejoindreUnGroupeForm", return_value=form_mock):
#                 with patch.object(Appartenir, "add", side_effect=Exception("erreur DB")):
#                     response = rejoindre_groupe.__wrapped__(
#                         id_etudiant=etu.get_id_etudiant(),
#                         num_evaluation=eva.get_num_evaluation(),
#                     )
#         assert response.status_code == 302

#         # Vérifie qu'aucune appartenance n'a été créée
#         app = Appartenir.query.filter_by(
#             id_etudiant=etu.get_id_etudiant(),
#             id_groupe=grp.get_id_groupe(),
#         ).first()
#         assert app is None


# # ────────────────────────────────────────────
# # Tests eraser_groupe
# # ────────────────────────────────────────────

# def test_eraser_groupe_aucun_groupe(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         with testapp.test_request_context():
#             response = eraser_groupe.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=eva.get_num_evaluation(),
#             )
#         assert response.status_code == 302


# def test_eraser_groupe_dernier_membre(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         grp = Groupe(etu.get_prenom_etudiant(), 4, eva.get_num_evaluation())
#         db.session.add(grp)
#         db.session.commit()

#         app = Appartenir(etu.get_id_etudiant(), grp.get_id_groupe())
#         db.session.add(app)
#         db.session.commit()

#         id_groupe = grp.get_id_groupe()

#         with testapp.test_request_context():
#             response = eraser_groupe.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=eva.get_num_evaluation(),
#             )
#         assert response.status_code == 302

#         # Vérifie que le groupe a été supprimé
#         assert Groupe.query.get(id_groupe) is None


# def test_eraser_groupe_reste_des_membres(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         autre_etu = Etudiant("Dupont", "Alice", 2, "1234")
#         db.session.add(autre_etu)
#         db.session.commit()

#         nom_groupe = f"{etu.get_prenom_etudiant()}, {autre_etu.get_prenom_etudiant()}"
#         grp = Groupe(nom_groupe, 4, eva.get_num_evaluation())
#         db.session.add(grp)
#         db.session.commit()

#         db.session.add(Appartenir(etu.get_id_etudiant(), grp.get_id_groupe()))
#         db.session.add(Appartenir(autre_etu.get_id_etudiant(), grp.get_id_groupe()))
#         db.session.commit()

#         id_groupe = grp.get_id_groupe()

#         with testapp.test_request_context():
#             response = eraser_groupe.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=eva.get_num_evaluation(),
#             )
#         assert response.status_code == 302

#         # Vérifie que le groupe existe toujours
#         grp_maj = Groupe.query.get(id_groupe)
#         assert grp_maj is not None

#         # Vérifie que le prénom de l'étudiant a été retiré du nom
#         assert etu.get_prenom_etudiant() not in grp_maj.get_nom_groupe()
#         assert autre_etu.get_prenom_etudiant() in grp_maj.get_nom_groupe()
