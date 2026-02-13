# import pytest
# from EvalO.app import db
# from EvalO.model.livrable import Livrable


# @pytest.fixture(scope="function")
# def testapp():
#     from flask import Flask
#     app = Flask("test_model_livrable")
#     app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
#     app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

#     db.init_app(app)

#     with app.app_context():
#         db.create_all()
#         yield app
#         db.session.remove()
#         db.drop_all()


# def test_livrable_init(testapp):
#     """
#     Test du constructeur
#     """
#     with testapp.app_context():
#         liv = Livrable(1, "Compte rendu", 20.0, 2, "mixte")

#         assert isinstance(liv.get_id_livrable(), int)
#         assert liv.get_description_livrable() == "Compte rendu"
#         assert liv.get_bareme_livrable() == 20.0
#         assert liv.get_num_evaluation() == 2


# def test_livrable_repr(testapp):
#     """
#     Test du __repr__ corrigé
#     """
#     with testapp.app_context():
#         liv = Livrable(1, "Rapport final", 15.0, 3, "mixte")

#         assert repr(liv) == "<Livrable (1)Rapport final>"
