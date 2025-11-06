from EvalO.app import db
from EvalO.model.enseignant import Enseignant

def test_enseignant_init():
    ens = Enseignant('Cricri', 'DAL')
    assert ens.nom_enseignant == 'Cricri'
    assert ens.prenom_enseignant == 'DAL'

def test_enseignant_repr(testapp): 
    with testapp.app_context():
        ens = db.session.get(Enseignant, 1)
        assert repr(ens) == "<Enseignant Cricri DAL>"