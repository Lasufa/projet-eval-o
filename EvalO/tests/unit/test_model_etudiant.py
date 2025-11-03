from EvalO.model.etudiant import Etudiant
def test_etudiant_init():
    etu = Etudiant('Cricri', 'DAL', 3)
    assert etu.nomEtudiant == 'Cricri'
    assert etu.prenomEtudiant == 'DAL'
    assert etu.anneeBUT == 3

def test_etudiant_repr(testapp): 
    with testapp.app_context():
        etu=Etudiant.query.get(1)
        assert repr(etu) == "<Etudiant Doe John de la promotion 2>"