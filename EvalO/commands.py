from .app import app, db
import click, logging as lg
from EvalO.model import *


@app.cli.command()
@click.argument('filename')
def loaddb(filename):
    '''Creates the tables and populates them with data.'''
    # création de toutes les tables
    db.drop_all()
    db.create_all()

    # chargement de notre jeu de données
    import yaml
    with open(filename, 'r') as file:
        data = yaml.safe_load(file)

    for table_name, rows in data.items():
        match table_name :
            case 'ETUDIANT':
                for row in rows:
                    etu = Etudiant(
                        nom_etudiant=row['nomEtudiant'],
                        prenom_etudiant=row['prenomEtudiant'],
                        annee_but=row['anneeBUT']
                    )
                    db.session.add(etu)
                    db.session.commit()
            case 'ENSEIGNANT':
                for row in rows:
                    ens = Enseignant(
                        nom_enseignant=row['nomEnseignant'],
                        prenom_enseignant=row['prenomEnseignant']
                    )
                    db.session.add(ens)
                    db.session.commit()
            case 'GROUPE':
                for row in rows:
                    grp = Groupe(
                        nom_groupe=row['nomGroupe'],
                        nb_etu_max_groupe=row['nbEtuMaxGroupe'],
                        num_evaluation=row['numEvaluation'],
                        lien_git=row['lienGithub'],
                        note_groupe=row['noteGroupe']

                    )
                    db.session.add(grp)
                    db.session.commit()
            case 'EVALUATION':
                for row in rows:
                    eval = Evaluation(
                        nom_evaluation=row['nomEvaluation'],
                        description_evaluation=row['descriptionEvaluation'],
                        date_creation=row['dateCreation'],
                        coef_evaluation=row['coefEvaluation'],
                        git_demande=row['gitDemande'],
                        id_ressource=row['idRessource']
                    )
                    db.session.add(eval)
                    db.session.commit()
            case 'LIVRABLE':
                for row in rows:
                    livr = Livrable(
                        id_livrable=row['idLivrable'],
                        description_livrable=row['descriptionLivrable'],
                        bareme_livrable=row['baremeLivrable'],
                        num_evaluation=row['numEvaluation'],
                        livrable_individuel=row['livrableIndividuel']
                    )
                    db.session.add(livr)
                    db.session.commit()
            case 'COMPETENCE':
                for row in rows:
                    comp = Competence(
                        nom_competence=row['nomCompetence']
                    )
                    db.session.add(comp)
                    db.session.commit()
            case 'RESSOURCE':
                for row in rows:
                    res = Ressource(
                        nom_ressource=row['nomRessource'],
                        promo_cible=row['promoCible'],
                        est_sae=row['estSAE'],
                        est_en_groupe=row['estEnGroupe'],
                        semsestre_ressource=row['semestreRessource']
                    )
                    db.session.add(res)
                    db.session.commit()
            case 'APPRENTISSAGE':
                for row in rows:
                    appr = Apprentissage(
                        num_apprentissage=row['numApprentissage'],
                        desc_apprentissage=row['descriptionApprentissage'],
                        num_competence=row['numCompetence']
                    )
                    db.session.add(appr)
                    db.session.commit()
            case 'BONUS':
                for row in rows:
                    bon = Bonus(
                        id_bonus=row['idBonus'],
                        description_bonus=row['descriptionBonus'],
                        bareme_bonus=row['baremeBonus'],
                        num_evaluation=row['numEvaluation'],
                        bonus_individuel=row['bonusIndividuel']
                    )
                    db.session.add(bon)
                    db.session.commit()
            case 'POSSEDER':
                for row in rows:
                    poss = Posseder(
                        id_ressource=row['idRessource'],
                        num_competence=row['numCompetence'],
                        coeff_ressource=row['coeffRessource']
                    )
                    db.session.add(poss)
                    db.session.commit()
            case 'APPARTENIR':
                for row in rows:
                    appart = Appartenir(
                        id_groupe=row['idGroupe'],
                        id_etudiant=row['idEtudiant']
                    )
                    db.session.add(appart)
                    db.session.commit()
            case 'OBTENIR_TOTAL':
                for row in rows:
                    obt = ObtenirTotal(
                        id_etudiant=row['idEtudiant'],
                        id_evaluation=row['numEvaluation'],
                        note_etu=row['noteEtu'],
                        note_auto_eval=row['noteAutoEvaluation']
                    )
                    db.session.add(obt)
                    db.session.commit()
            case 'REMPLIR':
                for row in rows:
                    remp = Remplir(
                        id_etudiant=row['idEtudiant'],
                        num_evaluation=row['numEvaluation'],
                        id_enseignant=row['idEnseignant'],
                        note_individuelle_choisi=row['noteIndividuelleChoisi']
                    )
                    db.session.add(remp)
                    db.session.commit()
            case 'CRITERE':
                for row in rows:
                    crit = Critere(
                        id_critere=row['idCritere'],
                        nom_critere=row['nomCritere'],
                        bareme_critere=row['baremeCritere'],
                        critere_individuel=row['critereIndividuel'],
                        num_apprentissage=row['numApprentissage'],
                        num_evaluation=row['numEvaluation']
                    )
                    db.session.add(crit)
                    db.session.commit()
            case 'RECEVOIR':
                for row in rows:
                    rec = Recevoir(
                        id_etudiant=row['idEtudiant'],
                        num_evaluation=row['numEvaluation'],
                        note_finale=row['noteFinale'],
                        feedback=row['feedback']
                    )
                    db.session.add(rec)
                    db.session.commit()
            case 'OBTENIR_CRITERE':
                for row in rows:
                    obtc = ObtenirCritere(
                        id_etudiant=row['idEtudiant'],
                        id_critere=row['idCritere'],
                        note_critere_etudiant=row['noteCritere'],
                        num_evaluation=row['numEvaluation']
                    )
                    db.session.add(obtc)
                    db.session.commit()
            case 'OBTENIR_BONUS':
                for row in rows:
                    obtb = ObtenirBonus(
                        id_etudiant=row['idEtudiant'],
                        id_bonus=row['idBonus'],
                        note_bonus_etudiant=row['noteBonus']
                    )
                    db.session.add(obtb)
                    db.session.commit()
            case 'OBTENIR_LIVRABLE':
                for row in rows:
                    obtl = ObtenirLivrable(
                        id_etudiant=row['idEtudiant'],
                        id_livrable=row['idLivrable'],
                        note_livrable_etudiant=row['noteLivrable']
                    )
                    db.session.add(obtl)
                    db.session.commit()
            case 'OBTENIR_LIVRABLE_GROUPE':
                for row in rows:
                    obtlg = ObtenirLivrableGroupe(
                        id_groupe=row['idGroupe'],
                        id_livrable=row['idLivrable'],
                        note_livrable_groupe=row['noteLivrableGroupe']
                    )
                    db.session.add(obtlg)
                    db.session.commit()
            case 'OBTENIR_CRITERE_GROUPE':
                for row in rows:
                    obtcg = ObtenirCritereGroupe(
                        id_groupe=row['idGroupe'],
                        id_critere=row['idCritere'],
                        note_critere_groupe=row['noteCritereGroupe'],
                        num_evaluation=row['numEvaluation']
                    )
                    db.session.add(obtcg)
                    db.session.commit()
            case 'OBTENIR_BONUS_GROUPE':
                for row in rows:
                    obtbg = ObtenirBonusGroupe(
                        id_groupe=row['idGroupe'],
                        id_bonus=row['idBonus'],
                        note_bonus_groupe=row['noteBonusGroupe']
                    )
                    db.session.add(obtbg)
                    db.session.commit()
    db.session.commit()

    lg.warning('Database initialized!')