from EvalO.app import db
from EvalO.model.etudiant import Etudiant

def test_etudiant_init():
    etu = Etudiant('Cricri', 'DAL', 3)
    assert etu.nom_etudiant == 'Cricri'
    assert etu.prenom_etudiant == 'DAL'
    assert etu.annee_but == 3

def test_etudiant_repr(testapp): 
    with testapp.app_context():
        etu = db.session.get(Etudiant, 1)
        assert repr(etu) == "<Etudiant Doe John de la promotion 2>"