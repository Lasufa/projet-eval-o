from datetime import datetime
from EvalO.app import session
from EvalO.model.ressource import Ressource
from sqlalchemy import and_, or_



def str_to_date(str_obj: str) -> datetime:
    return datetime.strptime(str_obj, '%Y-%m-%d').date()


def liste_ressource(promo_cible: int) -> list:
    lesRessources = session.query(Ressource).filter(and_(Ressource.promo_cible==promo_cible, Ressource.est_sae==False)).all()
    liste = []
    for res in lesRessources:
        liste.append( (res.id_ressource, res.nom_ressource))
    return liste
