import pytest
from EvalO.app import db
from EvalO.model.livrable import Livrable, autoincrement_livrable


@pytest.fixture(scope="function")
def testapp():
    from flask import Flask
    app = Flask("test_model_livrable")
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


def test_autoincrement_livrable_empty_db(testapp):
    """
    Base vide → premier id = 0
    """
    with testapp.app_context():
        assert autoincrement_livrable() == 0


def test_autoincrement_livrable_with_existing_ids(testapp):
    """
    Si un livrable avec id=0 existe, le suivant doit être 1
    """
    with testapp.app_context():
        liv = Livrable("Livrable 1", 10.0, 1)
        liv.set_id_livrable(0)
        liv.add()
        db.session.commit()

        assert autoincrement_livrable() == 1


def test_livrable_init(testapp):
    """
    Test du constructeur
    """
    with testapp.app_context():
        liv = Livrable("Compte rendu", 20.0, 2)

        assert isinstance(liv.get_id_livrable(), int)
        assert liv.get_description_livrable() == "Compte rendu"
        assert liv.get_bareme_livrable() == 20.0
        assert liv.get_num_evaluation() == 2


def test_livrable_repr(testapp):
    """
    Test du __repr__ corrigé
    """
    with testapp.app_context():
        liv = Livrable("Rapport final", 15.0, 3)

        assert repr(liv) == "<Livrable Rapport final>"
