from EvalO.app import db
from EvalO.model.appartenir import Appartenir


def test_appartenir_init():
    appart = Appartenir(1, 2)
    assert appart.id_etudiant == 1
    assert appart.id_groupe == 2


def test_appartenir_get_id_etudiant():
    appart = Appartenir(3, 4)
    assert appart.get_id_etudiant() == 3


def test_appartenir_repr():
    appart = Appartenir(5, 6)
    assert repr(appart) == "<Appartenance Etudiant 5 au Groupe 6>"


def test_appartenir_db(testapp):
    """
    Vérifie l'insertion en base avec clé primaire composite
    """
    with testapp.app_context():
        appart = Appartenir(1, 1)
        db.session.add(appart)
        db.session.commit()

        found = db.session.query(Appartenir).first()
        assert found is not None
        assert found.get_id_etudiant() == 1
        assert found.get_id_groupe() == 1