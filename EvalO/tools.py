from datetime import datetime
from EvalO.app import session
from EvalO.model.ressource import Ressource
from sqlalchemy import and_, or_
from EvalO.model.etudiant import Etudiant



def str_to_date(str_obj: str) -> datetime:
    return datetime.strptime(str_obj, '%Y-%m-%d').date()


def liste_ressource(promo_cible: int) -> list:
    lesRessources = session.query(Ressource).filter(and_(Ressource.promo_cible==promo_cible, Ressource.est_sae==False)).all()
    liste = []
    for res in lesRessources:
        liste.append( (res.id_ressource, res.nom_ressource))
    return liste


def liste_etudiant(promo_cible: int, etudiants_a_retirer) -> list:
    """_summary_

    Args:
        promo_cible (int): _description_
        etudiants_a_retirer (_type_): _description_

    Returns:
        list: revoie la liste des etudiants de la promo cible n'appartenant pas a id_etudiants
    """
    lesEtudiants = session.query(Etudiant).filter(or_(Etudiant.annee_but==promo_cible)).all()
    liste = []
    for etu in lesEtudiants:
        if etu not in etudiants_a_retirer:
            liste.append( (etu.id_etudiant, etu.nom_etudiant + " " + etu.prenom_etudiant))
    return liste

def get_etudiant(id_etudiant):
    etudiant = session.query(Etudiant).filter_by(id_etudiant=id_etudiant).first()
    return etudiant.nom_etudiant + " " + etudiant.prenom_etudiant