# from datetime import date
# from unittest.mock import patch, MagicMock
# from EvalO.app import db
# from EvalO.views.etudiant.notes import (
#     envoi_git, notes_par_competences, dernieres_notes,
#     pop_up_statistiques, pop_up_afficher_git, notes_par_ressource,
#     notes_par_sae, consulter_feedback, auto_eval, inserer_auto_eval,
# )

# from EvalO.model import (
#     Etudiant, Evaluation, Appartenir, Groupe,
#     Competence, Recevoir, ObtenirTotal, Ressource, Posseder,
# )


# # ────────────────────────────────────────────
# # Helpers
# # ────────────────────────────────────────────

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


# def creer_evaluation_avec_note():
#     etu = Etudiant.query.first()
#     res = Ressource("RTest", 2, False, False, 1)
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

#     rec = Recevoir(etu.get_id_etudiant(), eva.get_num_evaluation(), 14.0)
#     db.session.add(rec)

#     ot = ObtenirTotal(etu.get_id_etudiant(), eva.get_num_evaluation(), 14.0, None, 13.0)
#     db.session.add(ot)

#     db.session.commit()
#     return etu, eva


# # ────────────────────────────────────────────
# # Tests envoi_git
# # ────────────────────────────────────────────

# def test_envoi_git_get(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         with testapp.test_request_context():
#             response = envoi_git.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=eva.get_num_evaluation(),
#             )
#         assert "Envoyer votre git" in str(response)


# def test_envoi_git_succes_avec_groupe(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         grp = Groupe(etu.get_prenom_etudiant(), 4, eva.get_num_evaluation())
#         db.session.add(grp)
#         db.session.commit()

#         app = Appartenir(etu.get_id_etudiant(), grp.get_id_groupe())
#         db.session.add(app)
#         db.session.commit()

#         form_mock = MagicMock()
#         form_mock.validate_on_submit.return_value = True
#         form_mock.get_lien_git.return_value = "https://github.com/test/repo"

#         with testapp.test_request_context():
#             with patch("EvalO.views.etudiant.notes.FormLienGit", return_value=form_mock):
#                 response = envoi_git.__wrapped__(
#                     id_etudiant=etu.get_id_etudiant(),
#                     num_evaluation=eva.get_num_evaluation(),
#                 )
#         assert response.status_code == 302

#         grp_maj = Groupe.query.get(grp.get_id_groupe())
#         assert grp_maj.get_lien_git() == "https://github.com/test/repo"


# def test_envoi_git_sans_groupe(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         form_mock = MagicMock()
#         form_mock.validate_on_submit.return_value = True
#         form_mock.get_lien_git.return_value = "https://github.com/test/repo"

#         with testapp.test_request_context():
#             with patch("EvalO.views.etudiant.notes.FormLienGit", return_value=form_mock):
#                 response = envoi_git.__wrapped__(
#                     id_etudiant=etu.get_id_etudiant(),
#                     num_evaluation=eva.get_num_evaluation(),
#                 )
#         assert response.status_code == 302


# def test_envoi_git_exception(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         grp = Groupe(etu.get_prenom_etudiant(), 4, eva.get_num_evaluation())
#         db.session.add(grp)
#         db.session.commit()

#         app = Appartenir(etu.get_id_etudiant(), grp.get_id_groupe())
#         db.session.add(app)
#         db.session.commit()

#         form_mock = MagicMock()
#         form_mock.validate_on_submit.return_value = True
#         form_mock.get_lien_git.return_value = "https://github.com/test/repo"

#         with testapp.test_request_context():
#             with patch("EvalO.views.etudiant.notes.FormLienGit", return_value=form_mock):
#                 with patch.object(Groupe, "set_lien_git", side_effect=Exception("erreur DB")):
#                     response = envoi_git.__wrapped__(
#                         id_etudiant=etu.get_id_etudiant(),
#                         num_evaluation=eva.get_num_evaluation(),
#                     )
#         assert response.status_code == 302


# # ────────────────────────────────────────────
# # Tests notes_par_competences
# # ────────────────────────────────────────────

# def test_notes_par_competences(testapp):
#     with testapp.app_context():
#         etu, _ = creer_evaluation_test()

#         with testapp.test_request_context():
#             response = notes_par_competences.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#             )
#         assert "Notes par comp" in str(response)


# def test_notes_par_competences_avec_ressources(testapp):
#     with testapp.app_context():
#         etu = Etudiant.query.first()
#         comp = Competence.query.first()

#         res = Ressource("RTest", 2025, False, False, 1)
#         db.session.add(res)
#         db.session.commit()

#         # Lier la compétence à la ressource via Posseder
#         poss = Posseder(res.get_id_ressource(), comp.get_num_competence(), 1.0)
#         db.session.add(poss)
#         db.session.commit()

#         with testapp.test_request_context():
#             response = notes_par_competences.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#             )
#         assert "Notes par comp" in str(response)


# def test_notes_par_competences_avec_moyenne(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         # On mock moyenne_generale pour retourner une note
#         with testapp.test_request_context():
#             with patch.object(Etudiant, "moyenne_generale", return_value=14.0):
#                 response = notes_par_competences.__wrapped__(
#                     id_etudiant=etu.get_id_etudiant(),
#                 )
#         assert "Notes par comp" in str(response)


# # ────────────────────────────────────────────
# # Tests dernieres_notes
# # ────────────────────────────────────────────

# def test_dernieres_notes(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         with testapp.test_request_context():
#             response = dernieres_notes.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#             )
#         assert "notes" in str(response).lower()


# def test_dernieres_notes_avec_sae(testapp):
#     with testapp.app_context():
#         etu = Etudiant.query.first()

#         res_sae = Ressource("SAE Test", 2, True, False, 1)
#         db.session.add(res_sae)

#         res_non_sae = Ressource("R Non SAE", 2, False, False, 1)
#         db.session.add(res_non_sae)
#         db.session.commit()

#         eva_sae = Evaluation(
#             nom_evaluation="Eval SAE",
#             description_evaluation="Desc",
#             date_creation=date(2026, 1, 1),
#             coef_evaluation=1.0,
#             git_demande=False,
#             id_ressource=res_sae.get_id_ressource(),
#         )
#         db.session.add(eva_sae)

#         eva_non_sae = Evaluation(
#             nom_evaluation="Eval Non SAE",
#             description_evaluation="Desc",
#             date_creation=date(2026, 1, 1),
#             coef_evaluation=1.0,
#             git_demande=False,
#             id_ressource=res_non_sae.get_id_ressource(),
#         )
#         db.session.add(eva_non_sae)
#         db.session.commit()

#         with testapp.test_request_context():
#             response = dernieres_notes.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#             )
#         result = str(response)
#         assert "notes" in result.lower()


# # ────────────────────────────────────────────
# # Tests pop_up_statistiques
# # ────────────────────────────────────────────

# def test_pop_up_statistiques(testapp):
#     with testapp.app_context():
#         etu , eval = creer_evaluation_avec_note()

#         with testapp.test_request_context():
#             response = pop_up_statistiques.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=eval.get_num_evaluation(),
#             )
#         result = str(response)
#         assert "Statistiques" in result


# def test_pop_up_statistiques_sans_auto_eval(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         # Juste une note finale, pas d'auto-évaluation
#         rec = Recevoir(etu.get_id_etudiant(), eva.get_num_evaluation(), 12.0)
#         db.session.add(rec)
#         db.session.commit()

#         with testapp.test_request_context():
#             response = pop_up_statistiques.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=eva.get_num_evaluation(),
#             )
#         assert "Statistiques" in str(response)


# # ────────────────────────────────────────────
# # Tests pop_up_afficher_git
# # ────────────────────────────────────────────

# def test_pop_up_afficher_git(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         with testapp.test_request_context():
#             response = pop_up_afficher_git.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=eva.get_num_evaluation(),
#             )
#         assert "Git" in str(response)


# # ────────────────────────────────────────────
# # Tests notes_par_ressource
# # ────────────────────────────────────────────

# def test_notes_par_ressource(testapp):
#     with testapp.app_context():
#         etu, _ = creer_evaluation_test()

#         with testapp.test_request_context():
#             response = notes_par_ressource.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#             )
#         assert "ressource" in str(response).lower()


# # ────────────────────────────────────────────
# # Tests notes_par_sae
# # ────────────────────────────────────────────

# def test_notes_par_sae(testapp):
#     with testapp.app_context():
#         etu, _ = creer_evaluation_test()

#         with testapp.test_request_context():
#             response = notes_par_sae.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#             )
#         assert "SAE" in str(response)


# # ────────────────────────────────────────────
# # Tests consulter_feedback
# # ────────────────────────────────────────────

# def test_consulter_feedback_avec_recevoir(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         rec = Recevoir(etu.get_id_etudiant(), eva.get_num_evaluation(), 15.0, "Bon travail")
#         db.session.add(rec)
#         db.session.commit()

#         with testapp.test_request_context():
#             response = consulter_feedback.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=eva.get_num_evaluation(),
#             )
#         assert "Feedback" in str(response)


# def test_consulter_feedback_sans_recevoir(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         with testapp.test_request_context():
#             response = consulter_feedback.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=eva.get_num_evaluation(),
#             )
#         assert response.status_code == 302


# # ────────────────────────────────────────────
# # Tests auto_eval (GET)
# # ────────────────────────────────────────────

# def test_auto_eval_get(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         with testapp.test_request_context():
#             response = auto_eval.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=eva.get_num_evaluation(),
#                 vue_associee="main_page",
#             )
#         assert "Auto" in str(response)


# # ────────────────────────────────────────────
# # Tests inserer_auto_eval (POST)
# # ────────────────────────────────────────────

# def test_inserer_auto_eval_note_invalide(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         form_mock = MagicMock()
#         form_mock.get_note.return_value = -5.0
#         form_mock.validate_on_submit.return_value = True

#         with testapp.test_request_context():
#             with patch("EvalO.views.etudiant.notes.AutoEvalForm", return_value=form_mock):
#                 response = inserer_auto_eval.__wrapped__(
#                     id_etudiant=etu.get_id_etudiant(),
#                     num_evaluation=eva.get_num_evaluation(),
#                 )
#         assert response.status_code == 302


# def test_inserer_auto_eval_note_trop_haute(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         form_mock = MagicMock()
#         form_mock.get_note.return_value = 25.0
#         form_mock.validate_on_submit.return_value = True

#         with testapp.test_request_context():
#             with patch("EvalO.views.etudiant.notes.AutoEvalForm", return_value=form_mock):
#                 response = inserer_auto_eval.__wrapped__(
#                     id_etudiant=etu.get_id_etudiant(),
#                     num_evaluation=eva.get_num_evaluation(),
#                 )
#         assert response.status_code == 302


# def test_inserer_auto_eval_creation(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         form_mock = MagicMock()
#         form_mock.get_note.return_value = 14.0
#         form_mock.validate_on_submit.return_value = True

#         with testapp.test_request_context():
#             with patch("EvalO.views.etudiant.notes.AutoEvalForm", return_value=form_mock):
#                 response = inserer_auto_eval.__wrapped__(
#                     id_etudiant=etu.get_id_etudiant(),
#                     num_evaluation=eva.get_num_evaluation(),
#                 )
#         assert response.status_code == 302

#         ot = ObtenirTotal.get_one(etu.get_id_etudiant(), eva.get_num_evaluation())
#         assert ot is not None
#         assert ot.get_note_auto_eval() == 14.0


# def test_inserer_auto_eval_mise_a_jour(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         # Créer un ObtenirTotal existant
#         ot = ObtenirTotal(etu.get_id_etudiant(), eva.get_num_evaluation(), None, None, 10.0)
#         db.session.add(ot)
#         db.session.commit()

#         form_mock = MagicMock()
#         form_mock.get_note.return_value = 16.0
#         form_mock.validate_on_submit.return_value = True

#         with testapp.test_request_context():
#             with patch("EvalO.views.etudiant.notes.AutoEvalForm", return_value=form_mock):
#                 response = inserer_auto_eval.__wrapped__(
#                     id_etudiant=etu.get_id_etudiant(),
#                     num_evaluation=eva.get_num_evaluation(),
#                 )
#         assert response.status_code == 302

#         ot_maj = ObtenirTotal.get_one(etu.get_id_etudiant(), eva.get_num_evaluation())
#         assert ot_maj.get_note_auto_eval() == 16.0


# def test_inserer_auto_eval_exception(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_test()

#         form_mock = MagicMock()
#         form_mock.get_note.return_value = 12.0
#         form_mock.validate_on_submit.return_value = True

#         with testapp.test_request_context():
#             with patch("EvalO.views.etudiant.notes.AutoEvalForm", return_value=form_mock):
#                 with patch.object(ObtenirTotal, "get_one", return_value=None):
#                     with patch("EvalO.views.etudiant.notes.db.session.add", side_effect=Exception("erreur DB")):
#                         response = inserer_auto_eval.__wrapped__(
#                             id_etudiant=etu.get_id_etudiant(),
#                             num_evaluation=eva.get_num_evaluation(),
#                         )
#         assert response.status_code == 302
