# from datetime import date

# import pytest
# from EvalO.model.evaluation import Evaluation
# from EvalO.model.recevoir import Recevoir
# from EvalO.model.ressource import Ressource
# from EvalO.model.competence import Competence
# from EvalO.model.posseder import Posseder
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


# def test_moyenne_min_max_evaluation(testapp):
#     with testapp.app_context():
#         eval1 = Evaluation("DS1", "Description DS1", date(2025, 11, 5), 1, False, 0)
#         eval2 = Evaluation("DS2", "Description DS2", date(2025, 12, 5), 1, False, 0)

#         r1 = Recevoir(id_etudiant=1, num_evaluation=1, note_finale=12.0)
#         r2 = Recevoir(id_etudiant=2, num_evaluation=1, note_finale=15.0)
#         r3 = Recevoir(id_etudiant=3, num_evaluation=1, note_finale=18.0)

#         r21 = Recevoir(id_etudiant=1, num_evaluation=2, note_finale=20.0)
#         r22 = Recevoir(id_etudiant=2, num_evaluation=2, note_finale=13.0)
#         r23 = Recevoir(id_etudiant=3, num_evaluation=2, note_finale=1.0)

#         eval1.set_relation_recevoir([r1, r2, r3])
#         eval2.set_relation_recevoir([r21, r22, r23])

#         assert eval1.moyenne_evaluation() == 15.0
#         print((20+13+1)/3)
#         assert eval2.moyenne_evaluation() == round(((20 + 13 + 1) / 3), 2)

#         assert eval1.min_promo() == 12.0
#         assert eval1.max_promo() == 18.0
#         assert eval2.min_promo() == 1.0
#         assert eval2.max_promo() == 20.0

#         eval3 = Evaluation("DS3", "Desc", date(2025, 12, 1), 1, False, 0)
#         eval3.set_relation_recevoir([])
#         assert eval3.moyenne_evaluation() is None
#         assert eval3.min_promo() is None
#         assert eval3.max_promo() is None


# def test_est_sae_et_en_groupe(testapp):
#     with testapp.app_context():
#         ressource=Ressource("SAE Web", 2, True, False, 2)
#         ressource.add()
#         db.session.commit()
#         eval1 = Evaluation("DS1", "Desc", date(2025, 11, 5), 1, False, 1)
#         assert eval1.est_sae()
#         assert not eval1.est_en_groupe()


# def test_get_coef_note_etudiant(testapp):
#     with testapp.app_context():
#         eval1 = Evaluation("DS1", "Desc", date(2025, 11, 5), 2, False, 0)
#         assert eval1.get_coef() == 2

#         r1 = Recevoir(id_etudiant=1, num_evaluation=1, note_finale=14.0)
#         eval1.num_evaluation = 1

#         # Mock SQLAlchemy query
#         # TODO: Pk?
#         class QueryMock:
#             def filter_by(self, **kwargs):
#                 class FirstMock:
#                     def first(self_inner):
#                         if kwargs.get('id_etudiant') == 1 and kwargs.get('num_evaluation') == 1:
#                             return r1
#                         return None
#                 return FirstMock()
#         Recevoir.query = QueryMock()
#         assert eval1.note_etudiant(1) == 14.0
#         assert eval1.note_etudiant(999) is None


# def test_competences_evaluation(testapp):
#     with testapp.app_context():
#         comp1 = Competence("Comp1"); comp1.num_competence = 1
#         comp2 = Competence("Comp2"); comp2.num_competence = 2
#         poss1 = Posseder(id_ressource=1, num_competence=1)
#         poss2 = Posseder(id_ressource=1, num_competence=2)

#         db.session.add_all([comp1, comp2, poss1, poss2])
#         db.session.commit()

#         eval1 = Evaluation("DS1", "Desc", date(2025, 11, 5), 1, False, 1)

#         # Mock filter_by avec .all()
#         class QueryMock:
#             def filter_by(self, **kwargs):
#                 class AllMock:
#                     def all(self_inner):
#                         if kwargs.get('id_ressource') == 1:
#                             return [poss1, poss2]
#                         return []
#                 return AllMock()
#         Posseder.query = QueryMock()

#         # Mock db.session.get
#         db.session.get = lambda model, key: comp1 if key == 1 else comp2 if key == 2 else None

#         comps = eval1.competences_evaluation()
#         assert comp1 in comps
#         assert comp2 in comps


# def test_ecart_type_evaluation_coverage(testapp):
#     with testapp.app_context():
#         eval1 = Evaluation("DS1", "Desc", date(2025, 11, 5), 1, False, 0)
#         assert eval1.ecart_type_evaluation() is None
