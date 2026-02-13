# from datetime import date

# from EvalO.app import db
# from EvalO.model.enseignant import Enseignant
# from EvalO.model.evaluation import Evaluation
# from EvalO.model.groupe import Groupe
# from EvalO.model.etudiant import Etudiant
# from EvalO.model.grille_note import GrilleNote
# from EvalO.model.grille_info import GrilleInfo

# def test_enseignant_init():
#     ens = Enseignant('Cricri', 'DAL', "1234")
#     assert ens.get_nom_enseignant() == 'Cricri'
#     assert ens.get_prenom_enseignant() == 'DAL'

# def test_enseignant_repr(testapp): 
#     with testapp.app_context():
#         # On crée l’enseignant dans la base pour le récupérer
#         ens = Enseignant('Cricri', 'DAL', "1234")
#         ens.add()
#         db.session.commit()

#         fetched = Enseignant.get_one(ens.get_id_enseignant())
#         assert fetched is not None
#         assert repr(fetched) == '<Enseignant Cricri DAL>'

# def test_enseignant_getters(testapp):
#     with testapp.app_context():
#         ens = Enseignant('Alice', 'Dupont', "1234")
#         ens.add()
#         db.session.commit()

#         fetched = Enseignant.get_one(ens.get_id_enseignant())
#         assert fetched.get_id_enseignant() == ens.get_id_enseignant()
#         assert fetched.get_nom_enseignant() == 'Alice'
#         assert fetched.get_prenom_enseignant() == 'Dupont'
