from EvalO.app import db
from EvalO.model.grille import Grille
from EvalO.model.critere import Critere
from EvalO.model.apprentissage import Apprentissage
from EvalO.model.competence import Competence
from EvalO.model.obtenir_critere import ObtenirCritere
from EvalO.model.obtenir_critere_groupe import ObtenirCritereGroupe
from EvalO.model.note_critere import NoteCritere
from EvalO.model.groupe import Groupe
from EvalO.model.etudiant import Etudiant
from EvalO.model.appartenir import Appartenir
from EvalO.model.grille_note import GrilleNote
from EvalO.model.grille_info import GrilleInfo


def test_put_in_grille_notes_etudiant(testapp):
    with testapp.app_context():
        grille = GrilleNote()
        c1 = Competence("Réaliser"); c1.num_competence = 1
        c2 = Competence("Optimiser"); c2.num_competence = 2
        c3 = Competence("Traiter"); c3.num_competence = 3

        a1 = Apprentissage("Boucles", num_competence=1); a1.num_apprentissage = "A1"
        a2 = Apprentissage("Arbres", num_competence=2); a2.num_apprentissage = "A2"

        grille.grille_notes = {
            c1.get_num_competence(): {a1.get_num_apprentissage(): {}},
            c2.get_num_competence(): {a2.get_num_apprentissage(): {}},
            c3.get_num_competence(): {}
        }

        critere = Critere("Lisibilité", 10.0, "O", num_apprentissage="A1", num_evaluation=1)
        db.session.add(critere)
        db.session.commit()

        obtention = ObtenirCritere(id_etudiant=10, id_critere=critere.id_critere, note_critere_etudiant=15)
        note_critere_etudiant = NoteCritere()
        note_critere_etudiant.put_note_etudiant(obtention.get_id_etudiant(), obtention.get_note_critere_etudiant())

        critere.relation_obtenir_critere = [obtention]

        Grille.build_apprentissages_from_nums_apprentissages = classmethod(lambda cls, nums: [a1])
        Grille.build_competences_from_apprentissages = classmethod(lambda cls, apps: [c1])

        grille.put_in_grille_notes_etudiant(10, critere)

        assert 1 in grille.get_grille_notes()
        assert "A1" in grille.get_grille_notes()[1]
        assert len(grille.get_grille_notes()[1]["A1"]) == 1
        assert grille.get_grille_notes()[1]["A1"][critere].get_note_etudiant(obtention.get_id_etudiant()) == note_critere_etudiant.get_note_etudiant(obtention.get_id_etudiant())


def test_put_in_grille_notes_groupe(testapp):
    with testapp.app_context():
        g = Groupe("GroupeTest", nb_etu_max_groupe=3, num_evaluation=2)
        db.session.add(g)
        db.session.commit()

        e1 = Etudiant("Dupont", "Jean", 2025)
        e2 = Etudiant("Martin", "Paul", 2025)
        db.session.add_all([e1, e2])
        db.session.commit()

        db.session.add_all([
            Appartenir(id_etudiant=e1.id_etudiant, id_groupe=g.id_groupe),
            Appartenir(id_etudiant=e2.id_etudiant, id_groupe=g.id_groupe)
        ])
        db.session.commit()

        grille = GrilleNote()
        c1 = Competence("Réaliser"); c1.num_competence = 1
        c2 = Competence("Optimiser"); c2.num_competence = 2
        a2 = Apprentissage("Arbres", num_competence=2); a2.num_apprentissage = "A2"

        grille.grille_notes = {c1.get_num_competence(): {}, c2.get_num_competence(): {a2.get_num_apprentissage(): {}}}

        critere = Critere("Structure", 5.0, "N", num_apprentissage="A2", num_evaluation=2)
        db.session.add(critere)
        db.session.commit()

        for etu in [e1, e2]:
            obtention_etudiant = ObtenirCritere(
                id_etudiant=etu.id_etudiant,
                id_critere=critere.id_critere,
                note_critere_etudiant=12
            )
            db.session.add(obtention_etudiant)
        db.session.commit()

        obtention_groupe = ObtenirCritereGroupe(
            id_groupe=g.id_groupe, id_critere=critere.id_critere, note_critere_groupe=14
        )
        db.session.add(obtention_groupe)
        db.session.commit()

        critere.relation_obtenir_critere_groupe = [obtention_groupe]

        ObtenirCritereGroupe.get_groupe_in_list = lambda self, id_groupe: self.relation_groupe

        Grille.build_apprentissages_from_nums_apprentissages = classmethod(lambda cls, nums: [a2])
        Grille.build_competences_from_apprentissages = classmethod(lambda cls, apps: [c2])

        grille.put_in_grille_notes_groupe(g.get_id_groupe(), critere)

        assert 2 in grille.get_grille_notes()
        assert "A2" in grille.get_grille_notes()[2]
        assert len(grille.get_grille_notes()[2]["A2"]) == 1


def test_put_critere(testapp):
    with testapp.app_context():
        grille = GrilleInfo()
        c1 = Competence("Réaliser"); c1.num_competence = 1
        c2 = Competence("Optimiser"); c2.num_competence = 2
        c3 = Competence("Traiter"); c3.num_competence = 3

        a1 = Apprentissage("Boucles", num_competence=1); a1.num_apprentissage = "A1"
        a2 = Apprentissage("Arbres", num_competence=2); a2.num_apprentissage = "A2"

        grille.grille_notes = {
            c1.get_num_competence(): {a1.get_num_apprentissage(): {}},
            c2.get_num_competence(): {a2.get_num_apprentissage(): {}},
            c3.get_num_competence(): {}
        }

        critere = Critere("Lisibilité", 10.0, "O", num_apprentissage="A1", num_evaluation=1)
        db.session.add(critere)
        db.session.commit()

        Grille.build_apprentissages_from_nums_apprentissages = classmethod(lambda cls, nums: [a1])
        Grille.build_competences_from_apprentissages = classmethod(lambda cls, apps: [c1])

        grille.put_critere(critere)

        assert 1 in grille.get_grille_info()
        assert "A1" in grille.get_grille_info()[1]
        assert len(grille.get_grille_info()[1]["A1"]) == 1
        assert critere in grille.get_grille_info()[1]["A1"]
