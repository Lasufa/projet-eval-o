from EvalO.views.main_views import *

def test_main_page(testapp, client):
    with testapp.app_context():
        response=client.get("/")
        assert response.status_code == 200
        assert "EvalO" in str(response.data)

def test_main_enseignant(testapp, client):
    with testapp.app_context():
        response=client.get("/professeur")
        assert response.status_code == 302

def test_main_etudiant(testapp, client):
    with testapp.app_context():
        response=client.get("/etudiant")
        assert response.status_code == 302

def test_login_enseignant(testapp, client):
    with testapp.app_context():
        response=client.get("/login-enseignant")
        assert response.status_code == 200
        assert "enseignant" in str(response.data)

def test_login_etudiant(testapp, client):
    with testapp.app_context():
        response=client.get("/login-etudiant")
        assert response.status_code == 200
        assert "nom_etudiant" in str(response.data)