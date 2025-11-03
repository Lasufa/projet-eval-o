import pytest
from EvalO.app import app , db
from EvalO.model.etudiant import Etudiant

@pytest.fixture
def testapp():
    app.config.update({"TESTING":True,"SQLALCHEMY_DATABASE_URI":
    "sqlite:///:memory:","WTF_CSRF_ENABLED": False})
    with app.app_context():
        db.create_all()
        # Ajouter un auteur de test
        etu1 = Etudiant('Doe', 'John', 2)
        db.session.add(etu1)
        db.session.commit()
    yield app
    # # Cleanup après les tests
    with app.app_context():
        db.drop_all()

        
@pytest.fixture
def client(testapp):
    return testapp.test_client()