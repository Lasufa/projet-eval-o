import pytest
from EvalO.app import db
from EvalO.model.critere import Critere
from EvalO.model.apprentissage import Apprentissage
from EvalO.model.obtenir_critere import ObtenirCritere
from EvalO.model.obtenir_critere_groupe import ObtenirCritereGroupe

def test_critere_init_and_repr(testapp):
    with testapp.app_context():
        c = Critere("Lisibilité", 10.0, "O", "A1", 1)
        assert c.get_nom_critere() == "Lisibilité"
        assert c.get_bareme_critere() == 10.0
        assert c.critere_est_individuel() == "O"
        assert c.get_num_apprentissage() == "A1"
        assert c.get_num_evaluation() == 1
        assert repr(c).startswith("<Critere (")

def test_critere_getters(testapp):
    with testapp.app_context():
        # Création d'un critère
        c = Critere("Structure", 5.0, "N", "A2", 2)
        c.add()
        db.session.commit()

        # Vérifie get_id_critere et get_num_apprentissage
        assert c.get_num_apprentissage() == "A2"

        # Vérifie les relations (devraient être vides à la création)
        assert c.get_relation_obtenir_critere_etudiant() == []
        assert c.get_relation_obtenir_critere_groupe() == []

def test_critere_with_obtention_relations(testapp):
    with testapp.app_context():
        # Création d'un critère
        c = Critere("Fonctionnalité", 8.0, "O", "A3", 3)
        c.add()
        db.session.commit()

        # Création d'une relation ObtenirCritere
        obt = ObtenirCritere(id_etudiant=1, id_critere=c.id_critere, note_critere_etudiant=7)
        obt.add()

        # Création d'une relation ObtenirCritereGroupe
        obtg = ObtenirCritereGroupe(id_groupe=1, id_critere=c.id_critere, note_critere_groupe=8)
        obtg.add()
        db.session.commit()

        # Vérifie que les getters renvoient bien les relations
        assert obt in c.get_relation_obtenir_critere_etudiant()
        assert obtg in c.get_relation_obtenir_critere_groupe()
