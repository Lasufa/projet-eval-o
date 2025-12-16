import yaml
from click.testing import CliRunner

from EvalO.app import app, db
from EvalO.model import (
    Etudiant, Enseignant, Groupe, Ressource, Evaluation,
    Livrable, Competence, Apprentissage, Bonus,
    Posseder, Appartenir, ObtenirTotal, Remplir,
    Critere, Recevoir, ObtenirCritere, ObtenirBonus,
    ObtenirLivrable, ObtenirLivrableGroupe,
    ObtenirCritereGroupe, ObtenirBonusGroupe
)

def make_yaml(tmp_path):
    data = {
        'ETUDIANT': [
            {'nomEtudiant': 'Dupont', 'prenomEtudiant': 'Alice', 'anneeBUT': 2}
        ],
        'ENSEIGNANT': [
            {'nomEnseignant': 'Cricri', 'prenomEnseignant': 'DAL'}
        ],
        'GROUPE': [
            {
                'nomGroupe': 'G1',
                'nbEtuMaxGroupe': 5,
                'numEvaluation': 1,
                'lienGithub': 'http://git',
                'noteGroupe': 15
            }
        ],
        'RESSOURCE': [
            {
                'nomRessource': 'Maths',
                'promoCible': 2024,
                'estSAE': False,
                'estEnGroupe': True,
                'semestreRessource': 1
            }
        ],
        'EVALUATION': [
            {
                'nomEvaluation': 'Eval1',
                'descriptionEvaluation': 'Desc',
                'dateCreation': '2024-01-01',
                'coefEvaluation': 1,
                'gitDemande': False,
                'idRessource': 1
            }
        ],
        'LIVRABLE': [
            {
                'descriptionLivrable': 'Liv1',
                'baremeLivrable': 20,
                'numEvaluation': 1
            }
        ],
        'COMPETENCE': [
            {'nomCompetence': 'Comp1'}
        ],
        'APPRENTISSAGE': [
            {
                'descriptionApprentissage': 'Appr1',
                'numCompetence': 1
            }
        ],
        'BONUS': [
            {
                'descriptionBonus': 'Bonus1',
                'baremeBonus': 2,
                'numEvaluation': 1
            }
        ],
        'POSSEDER': [
            {
                'idRessource': 1,
                'numCompetence': 1,
                'coeffRessource': 1
            }
        ],
        'APPARTENIR': [
            {
                'idGroupe': 1,
                'idEtudiant': 1
            }
        ],
        'OBTENIR_TOTAL': [
            {
                'idEtudiant': 1,
                'numEvaluation': 1,
                'noteEtu': 14,
                'noteAutoEvaluation': 15
            }
        ],
        'REMPLIR': [
            {
                'idEtudiant': 1,
                'numEvaluation': 1,
                'idEnseignant': 1,
                'noteIndividuelleChoisi': True
            }
        ],
        'CRITERE': [
            {
                'nomCritere': 'Crit1',
                'baremeCritere': 10,
                'critereIndividuel': True,
                'numApprentissage': 1,
                'numEvaluation': 1
            }
        ],
        'RECEVOIR': [
            {
                'idEtudiant': 1,
                'numEvaluation': 1,
                'noteFinale': 15,
                'feedback': 'OK'
            }
        ],
        'OBTENIR_CRITERE': [
            {
                'idEtudiant': 1,
                'idCritere': 1,
                'noteCritere': 8
            }
        ],
        'OBTENIR_BONUS': [
            {
                'idEtudiant': 1,
                'idBonus': 1,
                'noteBonus': 2
            }
        ],
        'OBTENIR_LIVRABLE': [
            {
                'idEtudiant': 1,
                'idLivrable': 1,
                'noteLivrable': 18
            }
        ],
        'OBTENIR_LIVRABLE_GROUPE': [
            {
                'idGroupe': 1,
                'idLivrable': 1,
                'noteLivrableGroupe': 17
            }
        ],
        'OBTENIR_CRITERE_GROUPE': [
            {
                'idGroupe': 1,
                'idCritere': 1,
                'noteCritereGroupe': 9
            }
        ],
        'OBTENIR_BONUS_GROUPE': [
            {
                'idGroupe': 1,
                'idBonus': 1,
                'noteBonusGroupe': 1
            }
        ],
    }

    file = tmp_path / 'data.yaml'
    file.write_text(yaml.safe_dump(data))
    return file


def test_loaddb_command(tmp_path):
    runner = CliRunner()
    yaml_file = make_yaml(tmp_path)

    with app.app_context():
        result = runner.invoke(app.cli, ['loaddb', str(yaml_file)])
        assert result.exit_code == 0

        assert db.session.get(Etudiant, 1) is not None
        assert db.session.get(Enseignant, 1) is not None
        assert db.session.get(Groupe, 1) is not None
        assert db.session.get(Ressource, 1) is not None
        assert db.session.get(Evaluation, 1) is not None
        assert db.session.get(Competence, 1) is not None
        assert db.session.get(Apprentissage, 1) is not None

        assert db.session.query(Critere).first() is not None
        assert db.session.query(Livrable).first() is not None
        assert db.session.query(Bonus).first() is not None
        assert db.session.query(Posseder).first() is not None
        assert db.session.query(Appartenir).first() is not None
        assert db.session.query(ObtenirTotal).first() is not None
        assert db.session.query(Remplir).first() is not None
        assert db.session.query(Recevoir).first() is not None
        assert db.session.query(ObtenirCritere).first() is not None
        assert db.session.query(ObtenirBonus).first() is not None
        assert db.session.query(ObtenirLivrable).first() is not None
        assert db.session.query(ObtenirLivrableGroupe).first() is not None
        assert db.session.query(ObtenirCritereGroupe).first() is not None
        assert db.session.query(ObtenirBonusGroupe).first() is not None