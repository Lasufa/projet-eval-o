# import pytest
# from EvalO.model.groupe import Groupe
# from EvalO.model.appartenir import Appartenir
# from EvalO.app import db

# @pytest.fixture(scope="function")
# def testapp():
#     from flask import Flask
#     app = Flask(__name__)
#     app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
#     app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
#     db.init_app(app)
#     with app.app_context():
#         db.create_all()
#         yield app
#         db.session.remove()
#         db.drop_all()


# def test_groupe_init_getters_repr(testapp):
#     with testapp.app_context():
#         g = Groupe("GroupeTest", nb_etu_max_groupe=5, num_evaluation=2, lien_git="https://git.com/test", note_groupe=14.5)
        
#         assert g.get_nom_groupe() == "GroupeTest"
#         assert g.get_num_evaluation() == 2
#         assert g.get_nb_etu_max_groupe() == 5
#         assert g.get_lien_git() == "https://git.com/test"
#         assert g.get_note_groupe() == 14.5
#         repr_str = repr(g)
#         assert "GroupeTest" in repr_str
#         assert "14.5" in repr_str
#         assert "5" in repr_str
#         assert "2" in repr_str


# def test_get_id_etudiants_with_mock(testapp):
#     with testapp.app_context():
#         g = Groupe("GroupeTest", nb_etu_max_groupe=3, num_evaluation=1)
#         g.set_id_groupe(1)
        
#         # Mock Appartenir.query.filter_by().all()
#         class QueryMock:
#             def filter_by(self_inner, **kwargs):
#                 class AllMock:
#                     def all(self2):
#                         class EtudiantGroupeMock:
#                             def get_id_etudiant(self_inner2):
#                                 return 10
#                         return [EtudiantGroupeMock(), EtudiantGroupeMock()]
#                 return AllMock()
        
#         Appartenir.query = QueryMock()
#         id_list = g.get_id_etudiants()
#         assert id_list == [10, 10]


# def test_bd_to_grille_groupe_placeholder(testapp):
#     with testapp.app_context():
#         g = Groupe("GroupeTest", nb_etu_max_groupe=3, num_evaluation=1)
#         # Comme bd_to_grille_groupe est vide pour l'instant
#         assert g.bd_to_grille_groupe() is None
