import yaml
from click.testing import CliRunner
from sqlalchemy import text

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
        'GROUPE': [
            {
                'nomGroupe': 'G1',
                'nbEtuMaxGroupe': 5,
                'numEvaluation': 1,
                'lienGithub': 'http://git',
                'noteGroupe': 15
            }
        ],
        'COMPETENCE': [
            {'nomCompetence': 'Comp1'}
        ],
        'APPRENTISSAGE': [
            {
                'numApprentissage': 'AC1.01',
                'descriptionApprentissage': 'Appr1',
                'numCompetence': 1
            }
        ],
        'LIVRABLE': [
            {
                'idLivrable': 1,
                'descriptionLivrable': 'Liv1',
                'baremeLivrable': 20,
                'numEvaluation': 1,
                'livrableIndividuel': False
            }
        ],
        'BONUS': [
            {
                'idBonus': 1,
                'descriptionBonus': 'Bonus1',
                'baremeBonus': 2,
                'numEvaluation': 1,
                'bonusIndividuel': True
            }
        ],
        'POSSEDER': [
            {
                'idRessource': 1,
                'numCompetence': 1,
                'coeffRessource': 1
            }
        ],
        'CRITERE': [
            {
                'idCritere': 1,
                'nomCritere': 'Crit1',
                'baremeCritere': 10,
                'critereIndividuel': True,
                'numApprentissage': 'AC1.01',
                'numEvaluation': 1
            }
        ],
        'APPARTENIR': [
            {
                'idGroupe': 1,
                'idEtudiant': 1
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
        'RECEVOIR': [
            {
                'idEtudiant': 1,
                'numEvaluation': 1,
                'noteFinale': 15,
                'feedback': 'OK'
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
        'OBTENIR_CRITERE': [
            {
                'idEtudiant': 1,
                'idCritere': 1,
                'numEvaluation':1,
                'noteCritere': 8
            }
        ],
        'OBTENIR_BONUS': [
            {
                'idEtudiant': 1,
                'idBonus': 1,
                'numEvaluation': 1,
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
                'numEvaluation': 1,
                'noteCritereGroupe': 9
            }
        ],
        'OBTENIR_BONUS_GROUPE': [
            {
                'idGroupe': 1,
                'idBonus': 1,
                'numEvaluation': 1,
                'noteBonusGroupe': 1
            }
        ],
    }

    file = tmp_path / 'data.yaml'
    file.write_text(yaml.safe_dump(data))
    return file


def test_loaddb_command(tmp_path):
    runner = CliRunner()
    yaml_file = 'EvalO/data/inserts_test.yaml'

    with app.app_context():
        db.session.execute(text("set FOREIGN_KEY_CHECKS=0;"))

        result = runner.invoke(app.cli, ['loaddb', str(yaml_file)])
        assert result.exit_code == 0

        assert Etudiant.get_one(1) is not None
        assert Enseignant.get_one(1) is not None
        assert Groupe.get_one(1) is not None
        assert Ressource.get_one(1) is not None
        assert Evaluation.get_one(1) is not None
        assert Competence.get_one(1) is not None
        assert Apprentissage.get_one('AC41.01') is not None

        assert Critere.get_one(num_evaluation=1, id_critere=20) is not None
        assert Livrable.get_one(num_evaluation=1) is not None
        assert Bonus.get_one(num_evaluation=3) is not None
        assert Posseder.get_one(num_competence=1, id_ressource=1) is not None
        assert Appartenir.get_one(id_etudiant=1, id_groupe=1) is not None
        assert ObtenirTotal.get_one(id_etudiant=1, num_evaluation=1) is not None
        assert Remplir.get_one(id_etudiant=1, num_evaluation=1, id_enseignant=10) is not None
        assert Recevoir.get_one(id_etudiant=1, num_evaluation=1) is not None
        assert ObtenirCritere.get_one(id_etudiant=1, num_evaluation=1, id_critere=20) is not None
        assert ObtenirBonus.get_one(id_etudiant=2, id_bonus=10) is not None
        assert ObtenirLivrable.get_one(id_etudiant=1, id_livrable=10) is not None
        assert ObtenirLivrableGroupe.get_one(id_groupe=1, id_livrable=10) is not None
        assert ObtenirCritereGroupe.get_one(id_groupe=2, num_evaluation=3, id_critere=21) is not None
        assert ObtenirBonusGroupe.get_one(id_groupe=2, id_bonus=10) is not None
        db.session.execute(text("set FOREIGN_KEY_CHECKS=1;"))