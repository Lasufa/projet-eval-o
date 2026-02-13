# from datetime import date

# import pytest
# from EvalO.app import db
# from EvalO.model import Ressource, Evaluation
# from EvalO.model.grille_note import GrilleNote
# from EvalO.model.grille_info import GrilleInfo
# from EvalO.model.apprentissage import Apprentissage
# from EvalO.model.competence import Competence
# from EvalO.model.critere import Critere
# from EvalO.model.obtenir_critere import ObtenirCritere
# from EvalO.model.obtenir_critere_groupe import ObtenirCritereGroupe
# from EvalO.model.note_critere import NoteCritere
# from EvalO.model.groupe import Groupe
# from EvalO.model.etudiant import Etudiant
# from EvalO.model.appartenir import Appartenir


# @pytest.fixture(scope='function')
# def testapp():
#     """Fixture Flask app pour tests"""
#     from EvalO.app import app
#     with app.app_context():
#         db.create_all()
#         yield app
#         db.session.remove()
#         db.drop_all()


# def test_put_in_grille_notes_etudiant(testapp):
#     with testapp.app_context():
#         grille = GrilleNote()
#         c1 = Competence("Réaliser"); c1.num_competence = 1
#         c1.add()
#         db.session.commit()
#         a1 = Apprentissage("A1", "Boucles", 1)
#         a1.add()
#         db.session.commit()

#         grille.set_grille_notes({c1.get_num_competence(): {a1.get_num_apprentissage(): {}}})

#         ressource = Ressource("SAE Web", 2, True, False, 2)
#         ressource.add()
#         db.session.commit()
#         eval1 = Evaluation("DS1", "Desc", date(2025, 11, 5), 1, False, 1)
#         eval1.add()
#         db.session.commit()

#         critere = Critere(1, "Lisibilité", 10.0, "mixte", "A1", 1)
#         critere.add()
#         db.session.commit()

#         etudiant=Etudiant("Kinder", "Pingui", 2, "1234")
#         etudiant.add()
#         db.session.commit()

#         obtention = ObtenirCritere(1, critere.get_id_critere(), 15, 1)
#         db.session.add(obtention)
#         db.session.commit()
#         note_critere_etudiant = NoteCritere()
#         note_critere_etudiant.put_note_etudiant(obtention.get_id_etudiant(), obtention.get_note_critere_etudiant())
#         critere.set_relation_obtenir_critere([obtention])
#         db.session.commit()

#         grille.put_in_grille_notes_etudiant(1, critere)

#         assert 1 in grille.get_grille_notes()
#         assert 'A1' in grille.get_grille_notes()[c1.get_nom_competence()]
#         assert len(grille.get_grille_notes()[c1.get_nom_competence()]['A1']) == 1
#         assert grille.get_grille_notes()[c1.get_nom_competence()]['A1'][critere].get_note_etudiant(obtention.get_id_etudiant()) == note_critere_etudiant.get_note_etudiant(obtention.get_id_etudiant())


# def test_put_in_grille_notes_groupe(testapp):
#     with testapp.app_context():
#         ressource = Ressource("SAE Web", 2, True, False, 2)
#         ressource.add()
#         db.session.commit()
#         eval1 = Evaluation("DS1", "Desc", date(2025, 11, 5), 1, False, 1)
#         eval1.add()
#         db.session.commit()

#         g = Groupe("GroupeTest", 3, 1)
#         g.add()
#         db.session.commit()

#         e1 = Etudiant("Dupont", "Jean", 2025, "1234")
#         e2 = Etudiant("Martin", "Paul", 2025, "1234")
#         Etudiant.add_all([e1, e2])
#         db.session.commit()

#         a1=Appartenir(e1.get_id_etudiant(), g.get_id_groupe())
#         a2=Appartenir(e2.get_id_etudiant(), g.get_id_groupe())
#         Appartenir.add_all([a1, a2])
#         db.session.commit()

#         grille = GrilleNote()
#         c2 = Competence("Optimiser")
#         c2.set_num_competence(2)
#         c2.add()
#         db.session.commit()
#         apprentissage = Apprentissage("AC2", "Arbres", 2)
#         apprentissage.add()
#         db.session.commit()
#         grille.set_grille_notes({c2.get_num_competence(): {apprentissage.get_num_apprentissage(): {}}})

#         critere = Critere(1, "Structure", 5.0, "groupe", "AC2", 1)
#         critere.add()
#         db.session.commit()

#         for etu in [e1, e2]:
#             obtention_etudiant = ObtenirCritere(etu.get_id_etudiant(), critere.get_id_critere(), 12, 1)
#             obtention_etudiant.add()
#         db.session.commit()

#         obtention_groupe = ObtenirCritereGroupe(g.get_id_groupe(), critere.get_id_critere(), 14, 1)
#         obtention_groupe.add()
#         db.session.commit()

#         critere.set_relation_obtenir_critere_groupe([obtention_groupe])

#         grille.put_in_grille_notes_groupe(g.get_id_groupe(), critere)
#         print(grille.get_grille_notes())

#         assert c2.get_nom_competence() in grille.get_grille_notes()
#         assert 'AC2' in grille.get_grille_notes()[c2.get_nom_competence()]
#         assert len(grille.get_grille_notes()[c2.get_nom_competence()]['AC2']) == 1


# def test_put_critere(testapp):
#     with testapp.app_context():
#         ressource = Ressource("SAE Web", 2, True, False, 2)
#         ressource.add()
#         db.session.commit()
#         eval1 = Evaluation("DS1", "Desc", date(2025, 11, 5), 1, False, 1)
#         eval1.add()
#         db.session.commit()

#         grille = GrilleInfo()
#         c1 = Competence("Réaliser")
#         c1.set_num_competence(1)
#         c1.add()
#         db.session.commit()
#         a1 = Apprentissage("AC3", "Boucles", 1)
#         a1.add()
#         db.session.commit()
#         grille.set_grille_info({c1.get_num_competence(): {a1.get_num_apprentissage(): []}})

#         critere = Critere(1, "Lisibilité", 10.0, "groupe", "AC3", 1)
#         critere.add()
#         db.session.commit()

#         grille.put_critere(critere)

#         assert 1 in grille.get_grille_info()
#         assert 'AC3' in grille.get_grille_info()[1]
#         assert len(grille.get_grille_info()[1]['AC3']) == 1
#         assert critere in grille.get_grille_info()[1]['AC3']
