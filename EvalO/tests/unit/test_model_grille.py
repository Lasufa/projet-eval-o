import pytest
from EvalO.app import db
from EvalO.model.grille import Grille
from EvalO.model.grille_note import GrilleNote
from EvalO.model.grille_info import GrilleInfo
from EvalO.model.apprentissage import Apprentissage
from EvalO.model.competence import Competence
from EvalO.model.critere import Critere
from EvalO.model.obtenir_critere import ObtenirCritere
from EvalO.model.obtenir_critere_groupe import ObtenirCritereGroupe
from EvalO.model.note_critere import NoteCritere
from EvalO.model.groupe import Groupe
from EvalO.model.etudiant import Etudiant
from EvalO.model.appartenir import Appartenir


@pytest.fixture(scope='function')
def testapp():
    """Fixture Flask app pour tests"""
    from EvalO.app import app
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


def test_put_in_grille_notes_etudiant(testapp):
    with testapp.app_context():
        grille = GrilleNote()
        c1 = Competence("Réaliser"); c1.num_competence = 1
        a1 = Apprentissage("Boucles", num_competence=1)
        a1.set_num_apprentissage(1)

        grille.set_grille_notes({c1.get_num_competence(): {a1.get_num_apprentissage(): {}}})

        critere = Critere("Lisibilité", 10.0, "O", num_apprentissage=1, num_evaluation=1)
        critere.add()
        db.session.commit()

        obtention = ObtenirCritere(id_etudiant=10, id_critere=critere.id_critere, note_critere_etudiant=15)
        note_critere_etudiant = NoteCritere()
        note_critere_etudiant.put_note_etudiant(obtention.get_id_etudiant(), obtention.get_note_critere_etudiant())
        critere.set_relation_obtenir_critere([obtention])

        Grille.build_apprentissages_from_nums_apprentissages = classmethod(lambda cls, nums: [a1])
        Grille.build_competences_from_apprentissages = classmethod(lambda cls, apps: [c1])

        grille.put_in_grille_notes_etudiant(10, critere)

        assert 1 in grille.get_grille_notes()
        assert 1 in grille.get_grille_notes()[1]
        assert len(grille.get_grille_notes()[1][1]) == 1
        assert grille.get_grille_notes()[1][1][critere].get_note_etudiant(obtention.get_id_etudiant()) == note_critere_etudiant.get_note_etudiant(obtention.get_id_etudiant())


def test_put_in_grille_notes_groupe(testapp):
    with testapp.app_context():
        g = Groupe("GroupeTest", nb_etu_max_groupe=3, num_evaluation=2)
        g.add()
        db.session.commit()

        e1 = Etudiant("Dupont", "Jean", 2025)
        e2 = Etudiant("Martin", "Paul", 2025)
        Etudiant.add_all([e1, e2])
        db.session.commit()

        a1=Appartenir(id_etudiant=e1.id_etudiant, id_groupe=g.id_groupe)
        a2=Appartenir(id_etudiant=e2.id_etudiant, id_groupe=g.id_groupe)
        Appartenir.add_all([a1, a2])
        db.session.commit()

        grille = GrilleNote()
        c2 = Competence("Optimiser")
        c2.set_num_competence(2)
        a2 = Apprentissage("Arbres", num_competence=2)
        a2.set_num_apprentissage(2)
        grille.set_grille_notes({c2.get_num_competence(): {a2.get_num_apprentissage(): {}}})

        critere = Critere("Structure", 5.0, "N", num_apprentissage=2, num_evaluation=2)
        critere.add()
        db.session.commit()

        for etu in [e1, e2]:
            obtention_etudiant = ObtenirCritere(
                id_etudiant=etu.id_etudiant,
                id_critere=critere.id_critere,
                note_critere_etudiant=12
            )
            obtention_etudiant.add()
        db.session.commit()

        obtention_groupe = ObtenirCritereGroupe(
            id_groupe=g.id_groupe, id_critere=critere.id_critere, note_critere_groupe=14
        )
        obtention_groupe.add()
        db.session.commit()

        critere.set_relation_obtenir_critere_groupe([obtention_groupe])

        class MockGroupe:
            def __init__(self, etudiants):
                self.etudiants = etudiants
            def get_id_etudiants(self):
                return [e.get_id_etudiant() for e in self.etudiants]

        ObtenirCritereGroupe.get_groupe_in_list = lambda self, id_groupe: MockGroupe([e1, e2])

        Grille.build_apprentissages_from_nums_apprentissages = classmethod(lambda cls, nums: [a2])
        Grille.build_competences_from_apprentissages = classmethod(lambda cls, apps: [c2])

        grille.put_in_grille_notes_groupe(g.get_id_groupe(), critere)

        assert 2 in grille.get_grille_notes()
        assert 2 in grille.get_grille_notes()[2]
        assert len(grille.get_grille_notes()[2][2]) == 1


def test_put_critere(testapp):
    with testapp.app_context():
        grille = GrilleInfo()
        c1 = Competence("Réaliser")
        c1.set_num_competence(1)
        a1 = Apprentissage("Boucles", num_competence=1)
        a1.set_num_apprentissage(1)
        grille.set_grille_info({c1.get_num_competence(): {a1.get_num_apprentissage(): []}})

        critere = Critere("Lisibilité", 10.0, "O", num_apprentissage=1, num_evaluation=1)
        critere.add()
        db.session.commit()

        Grille.build_apprentissages_from_nums_apprentissages = classmethod(lambda cls, nums: [a1])
        Grille.build_competences_from_apprentissages = classmethod(lambda cls, apps: [c1])

        grille.put_critere(critere)

        assert 1 in grille.get_grille_info()
        assert 1 in grille.get_grille_info()[1]
        assert len(grille.get_grille_info()[1][1]) == 1
        assert critere in grille.get_grille_info()[1][1]


def test_grille_classmethods(testapp):
    with testapp.app_context():
        c1 = Competence("Comp1")
        c1.set_num_competence(1)
        a1 = Apprentissage("Appr1", num_competence=1)
        a1.set_num_apprentissage(1)

        # Mock query.get pour test unit
        Apprentissage.query.get = lambda num: a1 if num == a1.get_num_apprentissage() else None
        Competence.query.get = lambda num: c1 if num == c1.get_num_competence() else None

        apprentissages = Grille.build_apprentissages_from_nums_apprentissages([1])
        competences = Grille.build_competences_from_apprentissages(apprentissages)

        # Comparaison via IDs et attributs pour éviter mismatch d'instances
        assert [a.get_num_apprentissage() for a in apprentissages] == [a1.get_num_apprentissage()]
        assert [c.get_num_competence() for c in competences] == [c1.get_num_competence()]
