# from datetime import date
# from EvalO.app import db
# from EvalO.views.enseignant.evaluations import *

# from EvalO.model import *

# from unittest.mock import patch, MagicMock


# def creer_ressource_sae():
#     """Crée une ressource SAE pour les tests."""
#     res = Ressource("SAE Test", 2, True, False, 1)
#     db.session.add(res)
#     db.session.commit()
#     return res

# def creer_evaluation():
#     res = creer_ressource_sae()
#     evaluation = Evaluation("SAE Test", "desc", date.today(), 1, False, res.id_ressource)
#     db.session.add(evaluation)
#     db.session.commit()
#     return evaluation

# def test_bareme_apercu_enseignant(testapp):
#     with testapp.app_context():
#         res = creer_ressource_sae()
#         evaluation = Evaluation("SAE Test", "desc", date.today(), 1, False, res.id_ressource)
#         db.session.add(evaluation)
#         db.session.commit()
#         num_eval = evaluation.get_num_evaluation()
#         with testapp.test_request_context():
#             response = bareme_apercu_enseignant(num_evaluation=num_eval)
#         assert "ACS" in response

# def test_update_evaluation(testapp):
#     with testapp.app_context():
#         res = creer_ressource_sae()
#         evaluation = Evaluation("SAE Test", "desc", date.today(), 1, False, res.id_ressource)
#         db.session.add(evaluation)
#         db.session.commit()
#         num_eval = evaluation.get_num_evaluation()
#         with testapp.test_request_context():
#             response = update_evaluation.__wrapped__(num_evaluation=num_eval, promo_cible=2)
#         assert "Gérer les évaluations" in response

# def test_save_eval_simple(testapp):
#     with testapp.app_context():
#         res = creer_ressource_sae()
#         evaluation = creer_evaluation()
#         num_eval = evaluation.get_num_evaluation()
#         with testapp.test_request_context():
#             with patch('EvalO.views.enseignant.evaluations.CreerEvaluationForm') as MockForm:
#                 mock_form = MagicMock()
#                 mock_form.validate_on_submit.return_value = True
#                 mock_form.get_nom_evaluation.return_value = "SAE Test Updated"
#                 mock_form.get_coef_evaluation.return_value = 2
#                 mock_form.get_combo_box_ressource.return_value = res.id_ressource
#                 MockForm.return_value = mock_form
                
#                 response = save_eval_simple.__wrapped__(num_evaluation=num_eval, promo_cible=2)
        
#     assert response.status_code == 302
#     assert "/professeur/rechercher-evaluation/2" in response.location

# def test_save_eval_simple_form_invalide(testapp):
#     with testapp.app_context():
#         evaluation = creer_evaluation()
#         num_eval = evaluation.get_num_evaluation()

#         with testapp.test_request_context():
#             with patch('EvalO.views.enseignant.evaluations.CreerEvaluationForm') as MockForm:
#                 mock_form = MagicMock()
#                 mock_form.validate_on_submit.return_value = False
#                 MockForm.return_value = mock_form

#                 response = save_eval_simple.__wrapped__(num_evaluation=num_eval, promo_cible=2)

#     assert "Retour" in response

# def test_save_eval_simple_exception(testapp):
#     with testapp.app_context():
#         evaluation = creer_evaluation()
#         num_eval = evaluation.get_num_evaluation()

#         with testapp.test_request_context():
#             with patch('EvalO.views.enseignant.evaluations.CreerEvaluationForm') as MockForm:
#                 mock_form = MagicMock()
#                 mock_form.validate_on_submit.return_value = True
#                 mock_form.get_nom_evaluation.return_value = "SAE Test Updated"
#                 mock_form.get_coef_evaluation.return_value = 2
#                 mock_form.get_combo_box_ressource.return_value = 1100
#                 MockForm.return_value = mock_form

#                 response = save_eval_simple.__wrapped__(num_evaluation=num_eval, promo_cible=2)

#     assert response.status_code == 302
#     assert "/professeur/rechercher-evaluation/2" in response.location

# def test_delete_evaluation(testapp):
#     with testapp.app_context():
#         evaluation = creer_evaluation()
#         num_eval = evaluation.get_num_evaluation()

#         with testapp.test_request_context():
#             response = delete_evaluation.__wrapped__(num_evaluation=num_eval, promo_cible=2)

#     assert "oui" in response