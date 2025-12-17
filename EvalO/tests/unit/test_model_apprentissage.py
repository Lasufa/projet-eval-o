import pytest
from EvalO.app import db
from EvalO.model.apprentissage import Apprentissage

def test_apprentissage_init():
    a = Apprentissage("Boucles", 1)
    assert a.get_description_apprentissage() == "Boucles"
    assert a.get_num_competence() == 1

def test_apprentissage_repr():
    a = Apprentissage("Boucles", 1)
    a.set_num_apprentissage(10)
    assert repr(a) == "<Apprentissage (10) Boucles>"

def test_getters():
    a = Apprentissage("Boucles", 5)
    a.set_num_apprentissage(7)
    assert a.get_num_competence() == 5
    assert a.get_num_apprentissage() == 7

def test_ajouter_retirer_critere():
    a = Apprentissage("Boucles", 1)
    # On mock la liste de criteres
    a.criteres = []
    class CritereMock:
        pass

    c1 = CritereMock()
    c2 = CritereMock()

    a.ajouter_critere(c1)
    a.ajouter_critere(c2)
    assert len(a.criteres) == 2
    assert a.criteres[0] is c1

    a.retirer_critere(0)
    assert len(a.criteres) == 1
    assert a.criteres[0] is c2

def test_apprentissage_db(testapp):
    with testapp.app_context():
        a = Apprentissage("Test DB", 2)
        db.session.add(a)
        db.session.commit()

        found = db.session.query(Apprentissage).first()
        assert found is not None
        assert found.get_description_apprentissage() == "Test DB"
        assert found.get_num_competence() == 2