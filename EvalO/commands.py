from hashlib import sha256

from .app import app, db
import click
from EvalO.model import *


@app.cli.command()
@click.argument('filename')
def loaddb(filename):
    """Creates the tables and populates them with data."""
    import yaml
    m=sha256()

    db.drop_all()
    db.create_all()

    with open(filename, 'r') as file:
        data = yaml.safe_load(file)

    def insert(table, fn):
        for row in data.get(table, []):
            db.session.add(fn(row))
        db.session.commit()

    insert('ETUDIANT', lambda r: (
        lambda m: Etudiant(
            nom_etudiant=r['nomEtudiant'],
            prenom_etudiant=r['prenomEtudiant'],
            annee_but=r['anneeBUT'],
            mot_de_passe=m.hexdigest()
        )
    )(sha256(r['motDePasse'].encode())))

    insert('ENSEIGNANT', lambda r: (
        lambda m: Enseignant(
            nom_enseignant=r['nomEnseignant'],
            prenom_enseignant=r['prenomEnseignant'],
            mot_de_passe=m.hexdigest()
        )
    )(sha256(r['motDePasse'].encode())))

    insert('RESSOURCE', lambda r: Ressource(
        nom_ressource=r['nomRessource'],
        promo_cible=r['promoCible'],
        est_sae=r['estSAE'],
        est_en_groupe=r['estEnGroupe'],
        semsestre_ressource=r['semestreRessource']
    ))

    insert('EVALUATION', lambda r: Evaluation(
        nom_evaluation=r['nomEvaluation'],
        description_evaluation=r['descriptionEvaluation'],
        date_creation=r['dateCreation'],
        coef_evaluation=r['coefEvaluation'],
        git_demande=r['gitDemande'],
        id_ressource=r['idRessource']
    ))

    insert('GROUPE', lambda r: Groupe(
        nom_groupe=r['nomGroupe'],
        nb_etu_max_groupe=r['nbEtuMaxGroupe'],
        num_evaluation=r['numEvaluation'],
        lien_git=r['lienGithub'],
        note_groupe=r['noteGroupe'],
        note_git=r['noteGit']
    ))

    insert('COMPETENCE', lambda r: Competence(
        nom_competence=r['nomCompetence']
    ))

    insert('APPRENTISSAGE', lambda r: Apprentissage(
        num_apprentissage=r['numApprentissage'],
        desc_apprentissage=r['descriptionApprentissage'],
        num_competence=r['numCompetence'],
        cree_par_enseignant=r['creeParEnseignant']
    ))

    insert('CRITERE', lambda r: Critere(
        id_critere=r['idCritere'],
        nom_critere=r['nomCritere'],
        bareme_critere=r['baremeCritere'],
        mode_evaluation=r['modeEvaluation'],
        num_apprentissage=r['numApprentissage'],
        num_evaluation=r['numEvaluation']
    ))

    insert('LIVRABLE', lambda r: Livrable(
        id_livrable=r['idLivrable'],
        description_livrable=r['descriptionLivrable'],
        bareme_livrable=r['baremeLivrable'],
        num_evaluation=r['numEvaluation'],
        mode_evaluation=r['modeEvaluation'],
    ))

    insert('BONUS', lambda r: Bonus(
        id_bonus=r['idBonus'],
        description_bonus=r['descriptionBonus'],
        bareme_bonus=r['baremeBonus'],
        num_evaluation=r['numEvaluation'],
        mode_evaluation=r['modeEvaluation'],
    ))

    insert('POSSEDER', lambda r: Posseder(
        id_ressource=r['idRessource'],
        num_competence=r['numCompetence'],
        coeff_ressource=r['coeffRessource']
    ))

    insert('APPARTENIR', lambda r: Appartenir(
        id_etudiant=r['idEtudiant'],
        id_groupe=r['idGroupe']
    ))

    insert('REMPLIR', lambda r: Remplir(
        id_etudiant=r['idEtudiant'],
        num_evaluation=r['numEvaluation'],
        id_enseignant=r['idEnseignant'],
        note_individuelle_choisi=r['noteIndividuelleChoisi']
    ))

    insert('RECEVOIR', lambda r: Recevoir(
        id_etudiant=r['idEtudiant'],
        num_evaluation=r['numEvaluation'],
        note_finale=r['noteFinale'],
        feedback=r['feedback']
    ))

    insert('OBTENIR_TOTAL', lambda r: ObtenirTotal(
        id_etudiant=r['idEtudiant'],
        num_evaluation=r['numEvaluation'],
        note_etu=r['noteEtu'],
        note_git=r['noteGit'],
        note_auto_eval=r['noteAutoEvaluation']
    ))

    insert('OBTENIR_CRITERE', lambda r: ObtenirCritere(
        id_etudiant=r['idEtudiant'],
        id_critere=r['idCritere'],
        num_evaluation=r['numEvaluation'],
        note_critere_etudiant=r['noteCritere'],
        feedback_critere=r['feedbackCritere']
    ))

    insert('OBTENIR_BONUS', lambda r: ObtenirBonus(
        id_etudiant=r['idEtudiant'],
        id_bonus=r['idBonus'],
        note_bonus_etudiant=r['noteBonus']
    ))

    insert('OBTENIR_LIVRABLE', lambda r: ObtenirLivrable(
        id_etudiant=r['idEtudiant'],
        id_livrable=r['idLivrable'],
        note_livrable_etudiant=r['noteLivrable']
    ))

    insert('OBTENIR_LIVRABLE_GROUPE', lambda r: ObtenirLivrableGroupe(
        id_groupe=r['idGroupe'],
        id_livrable=r['idLivrable'],
        note_livrable_groupe=r['noteLivrableGroupe']
    ))

    insert('OBTENIR_CRITERE_GROUPE', lambda r: ObtenirCritereGroupe(
        id_groupe=r['idGroupe'],
        id_critere=r['idCritere'],
        num_evaluation=r['numEvaluation'],
        note_critere_groupe=r['noteCritereGroupe']
    ))

    insert('OBTENIR_BONUS_GROUPE', lambda r: ObtenirBonusGroupe(
        id_groupe=r['idGroupe'],
        id_bonus=r['idBonus'],
        note_bonus_groupe=r['noteBonusGroupe']
    ))

    click.echo("Database initialized!")
