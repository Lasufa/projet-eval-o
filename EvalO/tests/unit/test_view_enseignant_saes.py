# from datetime import date
# from unittest.mock import patch, MagicMock
# from EvalO.app import db, cache
# from EvalO.model import Evaluation, Ressource, Enseignant, Apprentissage, Competence
# from EvalO.views.enseignant import saes
# from EvalO.views.enseignant.saes import *


# def creer_ressource_sae():
#     """Crée une ressource SAE pour les tests."""
#     res = Ressource("SAE Test", 2, True, False, 1)
#     db.session.add(res)
#     db.session.commit()
#     return res

# def _mock_form(id_e):

#     mock = MagicMock()
#     mock.validate_on_submit.return_value = True
#     mock.get_nom_groupe.return_value = id_e
#     return mock


# def test_creer_sae_menu_key_none(testapp):
#     """Couvre la branche key_evaluation is None (l.16-22) → crée une éval en cache et redirige."""
#     with testapp.app_context():
#         creer_ressource_sae()
#         with testapp.test_request_context():
#             response = creer_sae_menu.__wrapped__(promo_cible=2, key_evaluation=None)
#         assert response.status_code == 302
#         assert "creer-sae" in response.location

# def test_retour_creer_sae(testapp):
#     with testapp.app_context():
#         creer_ressource_sae()
#         with testapp.test_request_context():
#             response = retour_creer_sae.__wrapped__(promo_cible=2)

#         assert response.status_code == 302
#         assert "/professeur" in response.location

# def test_retour_creer_sae_existante(testapp):
#     """Branche sae_is_new() == False (l.62-64) → supprime le cache et redirige vers rechercher_evaluation."""
#     with testapp.app_context():
#         cache.set('new_sae', "dummy", timeout=3000)
#         with testapp.test_request_context():
#             with patch.object(Evaluation, "sae_is_new", return_value=False):
#                 response = retour_creer_sae.__wrapped__(promo_cible=2)
#             assert response.status_code == 302
#             assert "rechercher" in response.location
#             assert cache.get('new_sae') is None

# def test_put_in_cache_sae(testapp):
#     """Couvre le cas normal (l.70-79) → charge l'éval en cache et redirige vers creer_sae_menu."""
#     with testapp.app_context():
#         res = creer_ressource_sae()
#         evaluation = Evaluation("SAE Test", "desc", date.today(), 1, False, res.id_ressource)
#         db.session.add(evaluation)
#         db.session.commit()
#         num_eval = evaluation.get_num_evaluation()
#         with testapp.test_request_context():
#             response = put_in_cache_sae.__wrapped__(promo_cible=2, num_evaluation=num_eval)
#         assert response.status_code == 302
#         assert "creer-sae" in response.location


# def test_put_in_cache_sae_introuvable(testapp):
#     """Couvre la branche évaluation introuvable (l.75-77) → flash erreur et redirige."""
#     with testapp.app_context():
#         with testapp.test_request_context():
#             response = put_in_cache_sae.__wrapped__(promo_cible=2, num_evaluation=1000)
#         assert response.status_code == 302
#         assert "rechercher" in response.location

# def test_modif_info_sae_form_valide(testapp):
#     """Couvre le cas normal (form valide) → met à jour l'éval et redirige."""
#     with testapp.app_context():
#         res = creer_ressource_sae()
#         evaluation = Evaluation("SAE Test", "desc", date.today(), 1, False, res.id_ressource)
#         db.session.add(evaluation)
#         db.session.commit()
#         num_eval = evaluation.get_num_evaluation()
#         cache.set(num_eval, evaluation, timeout=3000)
        
#         with testapp.test_request_context():
#             with patch('EvalO.views.enseignant.saes.CreerSaeForm') as MockForm:
#                 mock_form = MagicMock()
#                 mock_form.validate_on_submit.return_value = True
#                 mock_form.get_nom_sae.return_value = "SAE Modifiée"
#                 mock_form.get_coef_sae.return_value = 3
#                 mock_form.get_combo_box_ressource.return_value = res.id_ressource
#                 mock_form.get_description.return_value = "desc modifiée"
#                 mock_form.get_checkbox_demander_git.return_value = 'O'
#                 MockForm.return_value = mock_form
                
#                 response = modif_info_sae.__wrapped__(promo_cible=2, key_evaluation=num_eval)
        
#         assert response.status_code == 302
#         assert "creer-sae" in response.location

# def test_modif_info_sae_nom_deja_existant(testapp):
#     """Couvre la branche nom déjà existant → flash erreur et redirige."""
#     with testapp.app_context():
#         res = creer_ressource_sae()
#         evaluation = Evaluation("SAE Test", "desc", date.today(), 1, False, res.id_ressource)
#         existing_eval = Evaluation("SAE Existante", "desc", date.today(), 1, False, res.id_ressource)
#         db.session.add(evaluation)
#         db.session.add(existing_eval)
#         db.session.commit()
#         num_eval = evaluation.get_num_evaluation()
#         cache.set(num_eval, evaluation, timeout=3000)
        
#         with testapp.test_request_context():
#             with patch('EvalO.views.enseignant.saes.CreerSaeForm') as MockForm:
#                 mock_form = MagicMock()
#                 mock_form.validate_on_submit.return_value = True
#                 mock_form.get_nom_sae.return_value = "SAE Existante"
#                 mock_form.get_coef_sae.return_value = 3
#                 mock_form.get_combo_box_ressource.return_value = res.id_ressource
#                 mock_form.get_description.return_value = "desc"
#                 mock_form.get_checkbox_demander_git.return_value = 'O'
#                 MockForm.return_value = mock_form
                
#                 response = modif_info_sae.__wrapped__(promo_cible=2, key_evaluation=num_eval)
        
#         assert response.status_code == 302
#         assert "creer-sae" in response.location

# def test_modif_info_sae_form_invalide(testapp):
#     """Couvre le cas formulaire invalide → redirige sans mise à jour."""
#     with testapp.app_context():
#         res = creer_ressource_sae()
#         evaluation = Evaluation("SAE Test", "desc", date.today(), 1, False, res.id_ressource)
#         db.session.add(evaluation)
#         db.session.commit()
#         num_eval = evaluation.get_num_evaluation()
#         cache.set(num_eval, evaluation, timeout=3000)
        
#         with testapp.test_request_context():
#             with patch('EvalO.views.enseignant.saes.CreerSaeForm') as MockForm:
#                 mock_form = MagicMock()
#                 mock_form.validate_on_submit.return_value = False
#                 MockForm.return_value = mock_form
                
#                 response = modif_info_sae.__wrapped__(promo_cible=2, key_evaluation=num_eval)
        
#         assert response.status_code == 302
#         assert "creer-sae" in response.location