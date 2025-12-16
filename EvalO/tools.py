from datetime import datetime
from EvalO.app import session, cache
from EvalO.model.ressource import Ressource
from EvalO.model.apprentissage import Apprentissage
from EvalO.model.evaluation import Evaluation
from EvalO.model.competence import Competence
from sqlalchemy import and_, or_
from EvalO.model.etudiant import Etudiant
from EvalO.model.groupe import Groupe



def str_to_date(str_obj: str) -> datetime:
    return datetime.strptime(str_obj, '%Y-%m-%d').date()


def liste_ressource(promo_cible: int) -> list:
    les_ressources = session.query(Ressource).filter(and_(Ressource.promo_cible==promo_cible, Ressource.est_sae==False)).all()
    liste_des_ressources = []
    for res in les_ressources:
        liste_des_ressources.append((res.id_ressource, res.nom_ressource))
    return liste_des_ressources

def liste_ressource_sae(promo_cible: int) -> list:
    les_ressources = session.query(Ressource).filter(and_(Ressource.promo_cible==promo_cible, Ressource.est_sae==True)).all()
    liste_des_ressources = []
    for res in les_ressources:
        liste_des_ressources.append((res.id_ressource, res.nom_ressource + " (en groupe)" if res.est_en_groupe else res.nom_ressource + " (individuel)"))
    return liste_des_ressources

def liste_acs() -> list:
    les_acs = session.query(Apprentissage).all()
    liste_des_acs = []
    for ac in les_acs:
        liste_des_acs.append((ac.num_apprentissage, ac.desc_apprentissage))
    return liste_des_acs

def liste_competences() -> list:
    les_competences = session.query(Competence).all()
    liste_des_competences = []
    for comp in les_competences:
        liste_des_competences.append((comp.num_competence, comp.nom_competence))
    return liste_des_competences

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

def set_key_eval_in_cache(eval):
    new_evaluation = Evaluation(nom_evaluation=eval.nom_evaluation
                                , description_evaluation=eval.description_evaluation,
                                date_creation=eval.date_creation,
                                coef_evaluation=eval.coef_evaluation, 
                                git_demande=eval.git_demande, 
                                id_ressource=eval.id_ressource,
                                num_evaluation=eval.num_evaluation)
    new_evaluation.relation_critere = eval.relation_critere
    new_evaluation.relation_livrables = eval.relation_livrables
    new_evaluation.relation_bonus = eval.relation_bonus
    key_evaluation = 'new_sae'
    cache.set(key_evaluation, new_evaluation, timeout=3000)
    return key_evaluation

def sae_is_new():
    all_evals_ids = [e.num_evaluation for e in session.query(Evaluation).all()]
    if cache.get('new_sae').num_evaluation in all_evals_ids:
        return False
    else:
        return True

def liste_groupe(num_evaluation : int) -> list:
    les_groupes = session.query(Groupe).filter(Groupe.num_evaluation==num_evaluation).all()
    liste_des_groupes = []
    for grp in les_groupes:
        liste_des_groupes.append((grp.id_groupe, grp.nom_groupe))
    return liste_des_groupes