# from EvalO.app import db, cache
# from EvalO.views.enseignant.acs import *  
# from EvalO.model import *

# def test_gerer_acs(testapp):
#     with testapp.app_context():
#         with testapp.test_request_context('/professeur/gerer-acs'):
#             response = gerer_acs.__wrapped__()
#             assert isinstance(response, str)
#             assert "Gérer les apprentissages critiques" in response

# def test_creer_acs(testapp):
#     with testapp.app_context():
#         with testapp.test_request_context('/professeur/creer-ACS'):
#             response = creer_acs.__wrapped__()
#             assert isinstance(response, str)
#             assert "Confirmer" in response
