from .app import db
from __future__ import annotations

class Etudiant(db.Model):
    idEtudiant: int = db.Column(db.Integer, primary_key=True)
    nomEtudiant: str = db.Column(db.String(30))
    prenomEtudiant: str = db.Column(db.String(30))
    anneeBUT: int=db.Column(db.Integer)

    def __repr__(self) -> str:
        return '<Etudiant %s %s de la promotion %d>' % (self.nomEtudiant, self.prenomEtudiant, self.anneeBUT)

    def get_id_etudiant(self) -> int:
        return self.idEtudiant

    def get_nom_etudiant(self) -> str:
        return self.nomEtudiant

    def get_prenom_etudiant(self) -> str:
        return self.prenomEtudiant

    def get_annee_but(self) -> int:
        return self.anneeBUT

    def moyenne_generale(self) -> float:
        pass

class Enseignant(db.Model):
    idEnseignant: int = db.Column(db.Integer, primary_key=True)
    nomEnseignant: str = db.Column(db.String(30))
    prenomEnseignant: str = db.Column(db.String(30))
    evaluations: list[Evaluation] = []

    def __repr__(self) -> str:
        return "<Enseignant %s %s>" % (self.prenomEnseignant, self.nomEnseignant)

    def bd_to_grille_groupe(self, evaluation: Evaluation, groupe: Groupe) -> None:
        pass

    def bd_to_grille_etu(self, evaluation: Evaluation, etudiant: Etudiant) -> None:
        pass

    def ajouter_evaluation_simple_BD(self, evaluation: Evaluation) -> None:
        pass

    def grille_note_to_bd(self) -> GrilleNote:
        pass

    def grille_info_to_bd(self) -> GrilleInfo:
        pass

class Ressource(db.Model):
    idRessource: int = db.Column(db.Integer, primary_key=True)
    nomRessource: str = db.Column(db.String(30))
    estSAE: bool = db.Column(db.Boolean)
    estEnGroupe: bool = db.Column(db.Boolean)

    def __repr__(self) -> str:
        return "Ressource (%d) %s" % (self.idRessource, self.nomRessource)

class Evaluation(db.Model):
    numEvaluation: int = db.Column(db.Integer, primary_key=True)
    nomEvaluation: str = db.Column(db.String(20))
    descriptionEvaluation: str = db.Column(db.String(100))
    dateCreation: str = db.Column(db.DateTime)
    promoCible: int = db.Column(db.Integer)
    bareme: float = db.Column(db.Double)
    coefEvaluation: float = db.Column(db.Integer)
    gitDemande: bool = db.Column(db.Boolean)
    ressource: Ressource = None
    notes: list[Note] = []
    groupes: list[Groupe] = []
    etudiants: list[Etudiant] = []

    def __repr__(self) -> str:
        return '<Evaluation (%d) %s>' % (self.numEvaluation, self.nomEvaluation)

    def moyenne_promo(self) -> float:
        somme_notes = 0
        nb_notes= len(self.notes)
        for note in self.notes:
            somme_notes+=note
        return somme_notes/nb_notes

    def min_promo(self) -> Note:
        return min(self.notes)

    def max_promo(self) -> Note:
        return max(self.notes)

    def est_sae(self) -> bool:
        return self.ressource.est_sae()

    def ecart_type_promo(self) -> float:
        pass

    def est_en_groupe(self) -> bool:
        return self.ressource.est_en_groupe()

class Note(db.Model):
    idEtudiant: int = db.Column(db.Integer)
    numEvaluation: int = db.Column(db.Integer)
    noteEtudiant: float = db.Column(db.Integer)
    noteAutoEval: float = db.Column(db.Integer)
    feedback: str = db.Column(db.String(50))

    def __repr__(self) -> str:
        return "<Note pour l'étudiant %d sur l'évaluation %d: %d/20" % (self.idEtudiant, self.numEvaluation, self.feedback)

    def get_note(self) -> float:
        return self.noteEtudiant

    def get_feedback(self) -> str:
        return self.feedback

    def note_auto_eval(self) -> float:
        return self.noteAutoEval

class Promotion:
    etudiants: list[Etudiant] = []

    def moyenne_promo(self) -> float:
        moyennes_etudiants=0
        for etudiant in self.etudiants:
            moyennes_etudiants+=etudiant.moyenne_generale()
        return moyennes_etudiants/len(self.etudiants)

class Groupe(db.Model):
    idGroupe: int = db.Column(db.Integer, primary_key=True)
    nomGroupe: str = db.Column(db.String(30))

    def __repr__(self) -> str:
        return '<Groupe (%d) %s>' % (self.idGroupe, self.nomGroupe)

class Competence(db.Model):
    numCompetence: int = db.Column(db.Integer, primary_key=True)
    nomCompetence: str = db.Column(db.String(30))
    acs: list[ACS] = []

    def __repr__(self) -> str:
        return "<Compétence (%d) %s>" % (self.numCompetence, self.nomCompetence)

    def ressource_associes(self) -> list[Ressource]:
        pass

    def coefficient_ressource(self, ressource) -> float:
        pass

    class ACS(db.Model):
        numApprentissage: str = db.Column(db.String(10), primary_key=True)
        nomApprentissage: str = db.Column(db.String(30))
        competence: Competence = None
        criteres: list[Critere] = []

        def ajouter_critere(self, critere) -> None:
            self.criteres.append(critere)

        def retirer_critere(self, index) -> None:
            self.criteres.pop(index)

        def __repr__(self) -> str:
            return "<Apprnetissage (%s) %s>" % (self.numApprentissage, self.nomApprentissage)

    class Critere(db.Model):
        idCritere: int = db.Column(db.Integer, primary_key=True)
        nomCritere: str = db.Column(db.String(30))
        baremeCritere: float = db.Column(db.Double)
        critere_individuel: str = ""
        notesEtus: list[NoteCritereEtudiant] = []
        notesGroupes: list[NoteCritereGroupe] = []

        def __repr__(self) -> str:
            return "<Critere (%d) %s>" % (self.idCritere, self.nomCritere)

    class NoteCritereEtudiant(db.Model):
        idEtudiant: int = db.Column(db.Integer)
        idCritere: int = db.Column(db.Integer)
        note_critere_etudiant: float = db.Column(db.Integer)

        def __repr__(self) -> str:
            return "<Note Etudiant %d>" % self.idEtudiant

    class NoteCritereGroupe(db.Model):
        idGroupe: int = db.Column(db.Integer)
        idCritere: int = db.Column(db.Integer)
        note_critere_groupe: float = db.Column(db.Integer)

        def __repr__(self) -> str:
            return "<Note Groupe %d>" % self.idGroupe