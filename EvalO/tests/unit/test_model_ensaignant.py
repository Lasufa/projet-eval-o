from EvalO.model.enseignant import Enseignant
def test_etudiant_init():
    ens = Enseignant('Cricri', 'DAL')
    assert ens.nom_enseignant == 'Cricri'
    assert ens.prenom_enseignant == 'DAL'

def test_etudiant_repr(testapp): 
    with testapp.app_context():
        etu=Enseignant.query.get(1)
        assert repr(etu) == "<Enseignant Cricri DAL>"