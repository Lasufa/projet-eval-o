import pytest
from EvalO.app import app , db
from EvalO.model import *

@pytest.fixture
def testapp():
    app.config.update({"TESTING":True,"SQLALCHEMY_DATABASE_URI":
    "sqlite:///:memory:","WTF_CSRF_ENABLED": False})
    with app.app_context():
        db.drop_all()
        db.create_all()
        etu1 = Etudiant('Doe', 'John', 2, "1234")
        ens1 = Enseignant('Cricri', 'DAL', "1234")
        comp1 = Competence("Prog1")
        comp2 = Competence("Prog2")
        db.session.add_all([etu1, ens1, comp1, comp2])
        db.session.commit()
    yield app
    # Cleanup après les tests
    with app.app_context():
        db.drop_all()

        
@pytest.fixture
def client(testapp):
    return testapp.test_client()