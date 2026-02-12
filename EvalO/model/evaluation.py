from __future__ import annotations

from datetime import date, datetime

from EvalO.model.groupe import Groupe
from EvalO.model.obtenir_total import ObtenirTotal
from EvalO.model.remplir import Remplir

from ..app import db, cache
from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey
from EvalO.model.ressource import Ressource
from EvalO.model.competence import Competence
from EvalO.model.posseder import Posseder
from EvalO.model.recevoir import Recevoir
from EvalO.model.recevoir import Etudiant
from sqlalchemy import Date


class Evaluation(db.Model):
    __tablename__ = 'EVALUATION'

    num_evaluation = Column(Integer, primary_key=True, autoincrement=True)
    nom_evaluation = Column(String(50))
    description_evaluation = Column(String(1000))
    date_creation = Column(Date)
    coef_evaluation = Column(Float)
    git_demande = Column(Boolean)
    id_ressource = Column(Integer, ForeignKey('RESSOURCE.id_ressource'))

    relation_obtenir_total = relationship("ObtenirTotal", back_populates="relation_evaluation")
    relation_recevoir = relationship("Recevoir", back_populates="relation_evaluation")
    relation_remplir = relationship("Remplir", back_populates="relation_evaluation")
    relation_bonus = relationship("Bonus", back_populates="relation_evaluation")
    relation_critere = relationship("Critere", back_populates="relation_evaluation", cascade="all, delete-orphan", passive_deletes=True)
    relation_ressource = relationship("Ressource", back_populates="relation_evaluation")
    relation_groupe = relationship("Groupe", back_populates="relation_evaluation")
    relation_livrables = relationship("Livrable", back_populates="relation_evaluation")

    def __init__(self, nom_evaluation: str, description_evaluation: str, date_creation: date,
                 coef_evaluation: float, git_demande: bool, id_ressource: int, num_evaluation: int = None):
        self.nom_evaluation = nom_evaluation
        self.description_evaluation = description_evaluation
        self.date_creation = date_creation
        self.coef_evaluation = coef_evaluation
        self.git_demande = git_demande
        self.id_ressource = id_ressource
        if num_evaluation is not None:
            self.num_evaluation = num_evaluation

    def __repr__(self) -> str:
        return f"<Evaluation ({self.num_evaluation}) {self.nom_evaluation}>"

    @classmethod
    def get_one(cls, num_evaluation: int) -> Evaluation:
        return cls.query.filter_by(num_evaluation=num_evaluation).first()

    def get_ressource(self) -> Ressource:
        return Ressource.get_one(self.id_ressource)

    def est_note(self) -> bool:
        return len(self.relation_recevoir) > 0

    def get_notes(self) -> list[float]:
        return [r.get_note_finale() for r in self.relation_recevoir]

    def min_promo(self) -> float | None:
        if not self.est_note():
            return None
        return min(self.get_notes())

    def max_promo(self) -> float | None:
        if not self.est_note():
            return None
        return max(self.get_notes())

    def est_sae(self) -> bool:
        res = self.get_ressource()
        return res.ressource_est_sae() if res else False

    def est_en_groupe(self) -> bool:
        res = self.get_ressource()
        return res.ressource_est_en_groupe() if res else False

    def moyenne_evaluation(self) -> float | None:
        if not self.est_note():
            return None
        notes = self.get_notes()
        return sum(notes) / len(notes)

    def get_coef(self) -> float:
        return self.coef_evaluation

    def note_etudiant(self, id_etudiant: int):
        rec = Recevoir.query.filter_by(id_etudiant=id_etudiant, num_evaluation=self.num_evaluation).first()
        return rec.get_note_finale() if rec else None

    def ecart_type_evaluation(self):
        pass

    def competences_evaluation(self):
        competences = []
        if self.id_ressource is None:
            return competences

        liaisons = Posseder.query.filter_by(id_ressource=self.id_ressource).all()
        for liaison in liaisons:
            competence = db.session.get(Competence, liaison.num_competence)
            if competence is not None:
                competences.append(competence)
        return competences

    def get_id_ressource(self) -> int:
        return self.id_ressource

    def get_nom_evaluation(self) -> str:
        return self.nom_evaluation

    def get_num_evaluation(self):
        return self.num_evaluation
    
    def get_git_demande(self) -> bool:
        return self.git_demande
    
    def get_description_evaluation(self) -> str:
        return self.description_evaluation

    def get_relation_ressource(self):
        return self.relation_ressource
    
    def get_relation_groupe(self):
        return self.relation_groupe

    def get_date(self) -> date:
        if isinstance(self.date_creation, str):
            return datetime.strptime(self.date_creation, "%Y-%m-%d").date()
        return self.date_creation

    def set_key_eval_in_cache(self):
        key_evaluation = 'new_sae'
        cache.set(key_evaluation, self, timeout=3000)
        return key_evaluation

    @classmethod
    def sae_is_new(cls):
        all_evals_ids = [e.get_num_evaluation() for e in Evaluation.all()]
        return cache.get('new_sae').num_evaluation not in all_evals_ids

    @classmethod
    def all(cls):
        return db.session.query(cls).all()

    def set_nom_evaluation(self, nom_evaluation: str) -> None:
        self.nom_evaluation = nom_evaluation

    def set_coef(self, coef: float) -> None:
        self.coef_evaluation = coef

    def set_id_ressource(self, id_ressource: int) -> None:
        self.id_ressource = id_ressource

    def get_description(self):
        return self.description_evaluation

    def set_description(self, description):
        self.description_evaluation = description

    def set_git_demande(self, git_demande: bool):
        self.git_demande = git_demande

    def get_relation_critere(self):
        return self.relation_critere

    def get_relation_livrables(self):
        return self.relation_livrables

    def get_relation_bonus(self):
        return self.relation_bonus

    def get_relation_recevoir(self):
        return self.relation_recevoir

    def get_relation_obtenir_total(self):
        return self.relation_obtenir_total

    def add(self):
        db.session.add(self)

    def set_relation_recevoir(self, relation_recevoir):
        self.relation_recevoir = relation_recevoir

    def get_lien_git_etudiant(self, id_etudiant: int) -> str | None:
        if self.est_en_groupe():
            for relation_groupe in self.get_relation_groupe():
                for id_etudiant_groupe in relation_groupe.get_id_etudiants():
                    if id_etudiant_groupe == id_etudiant:
                        return relation_groupe.get_lien_git()
        return None

    @classmethod
    def add_all(cls, evaluations):
        db.session.add_all(evaluations)


    def update_note_inidviduel(self):
        all_recevoir = Recevoir.query.filter_by(num_evaluation=self.num_evaluation).all()
        all_id_etudiant = [recevoir.get_id_etudiant() for recevoir in all_recevoir]
        all_etudiant_note = [Etudiant.get_one(id_etudiant) for id_etudiant in all_id_etudiant] 
        for etudiant in all_etudiant_note:
            total_etudiant,total = etudiant.get_pts_individuel(self)
            print(total_etudiant, total)
            obtenir_total = ObtenirTotal.get_one(etudiant.id_etudiant, self.num_evaluation)
            if obtenir_total is not None:
                obtenir_total.set_note_etudiant(total_etudiant) 
                db.session.commit()

            note_finale = round((total_etudiant / total) * 20, 2) if total > 0 else 0.0   

            recevoir = Recevoir.get_one(etudiant.id_etudiant, self.num_evaluation)
            print(recevoir)
            if recevoir is not None:
                recevoir.set_note_finale(note_finale)
                print(f"note finale : {note_finale}")
                db.session.commit()
    
    def update_note_groupe(self):
        print("connard")
        all_groupe = Groupe.query.filter_by(num_evaluation=self.num_evaluation).all()
        for groupe in all_groupe:
            total_groupe , total_global_groupes = groupe.get_pts_groupe(self)
            print(total_groupe, total_global_groupes)
            print("ici")
            note_finale_groupe = round((total_groupe / total_global_groupes) * 20, 2) if total_global_groupes > 0 else 0.0
            print("la")
            groupe.set_note_groupe(total_groupe)
            db.session.commit()
            print("middle finger")
            print(groupe.membres_du_groupe())
            for etudiant in groupe.membres_du_groupe():
                total_etudiant, total_global_etudiants = etudiant.get_pts_individuel(self)
                print("fdp")
                print(total_etudiant, total_global_etudiants)
                note_finale_individuelle = round((total_etudiant / total_global_etudiants) * 20, 2) if total_global_etudiants > 0 else 0.0 
                obtenir_total = ObtenirTotal.get_one(etudiant.id_etudiant, self.num_evaluation)
                if obtenir_total is not None:
                    obtenir_total.set_note_etudiant(total_etudiant) 
                    db.session.commit()
                remplir = db.session.query(Remplir).filter_by(num_evaluation=self.num_evaluation, id_etudiant=etudiant.id_etudiant).first()
                recevoir = Recevoir.get_one(etudiant.id_etudiant, self.num_evaluation)
                if remplir is not None:
                    match remplir.get_note_individuelle_choisi():
                        case 'individuelle':
                            if recevoir is not None:
                                recevoir.set_note_finale(note_finale_individuelle)
                                db.session.commit()
                        case 'groupe':
                            if recevoir is not None:
                                recevoir.set_note_finale(note_finale_groupe)
                                db.session.commit()
                        case 'equitable':
                            if recevoir is not None:
                                recevoir.set_note_finale(round((note_finale_individuelle + note_finale_groupe) / 2, 2))
                                db.session.commit()




            
        

