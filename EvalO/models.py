from .app import db

class Etudiant(db.Model):
    idEtudiant = db.Column(db.Integer, primary_key=True)
    nomEtudiant = db.Column(db.String(30))
    prenomEtudiant = db.Column(db.String(30))
    anneeBUT=db.Column(db.Integer)

    def __repr__(self):
        return '<Etudiant %s %s de la promotion %d>' % (self.nomEtudiant, self.prenomEtudiant, self.anneeBUT)

    def get_id_etudiant(self):
        return self.idEtudiant

    def get_nom_etudiant(self):
        return self.nomEtudiant

    def get_prenom_etudiant(self):
        return self.prenomEtudiant

    def get_annee_but(self):
        return self.anneeBUT

    def moyenne_generale(self):
        pass

class Enseignant(db.Model):
    idEnseignant = db.Column(db.Integer, primary_key=True)
    nomEnseignant = db.Column(db.String(30))
    prenomEnseignant = db.Column(db.String(30))
    evaluations = []

    def __repr__(self):
        return "<Enseignant %s %s>" % (self.prenomEnseignant, self.nomEnseignant)

    def grille_to_bd(self, grille):
        pass

    def bd_to_grille_groupe(self, evaluation, groupe):
        pass

    def bd_to_grille_etu(self, evaluation, etudiant):
        pass

    def ajouter_evaluation_simple_BD(self, evaluation):
        pass

    def grille_note_to_bd(self):
        pass

    def grille_info_to_bd(self):
        pass

class Ressource(db.Model):
    idRessource = db.Column(db.Integer, primary_key=True)
    nomRessource = db.Column(db.String(30))
    estSAE = db.Column(db.Boolean)
    estEnGroupe = db.Column(db.Boolean)

    def __repr__(self):
        return "Ressource (%d) %s" % (self.idRessource, self.nomRessource)

class Evaluation(db.Model):
    numEvaluation = db.Column(db.Integer, primary_key=True)
    nomEvaluation = db.Column(db.String(20))
    descriptionEvaluation = db.Column(db.String(100))
    dateCreation = db.Column(db.DateTime)
    promoCible = db.Column(db.Integer)
    bareme = db.Column(db.Double)
    coefEvaluation = db.Column(db.Integer)
    gitDemande = db.Column(db.Boolean)
    ressource = None
    notes = []
    groupes = []
    etudiants = []


    def __repr__(self):
        return '<Evaluation (%d) %s>' % (self.numEvaluation, self.nomEvaluation)

    def moyenne_promo(self):
        somme_notes = 0
        nb_notes= len(self.notes)
        for note in self.notes:
            somme_notes+=note
        return somme_notes/nb_notes

    def min_promo(self):
        return min(self.notes)

    def max_promo(self):
        return max(self.notes)

    def est_sae(self):
        return self.ressource.est_sae()

    def ecart_type_promo(self):
        pass

    def est_en_groupe(self):
        return self.ressource.est_en_groupe()

class Note(db.Model):
    idEtudiant = db.Column(db.Integer)
    numEvaluation = db.Column(db.Integer)
    noteEtudiant = db.Column(db.Integer)
    noteAutoEval = db.Column(db.Integer)
    feedback = db.Column(db.String(50))

    def __repr__(self):
        return "<Note pour l'étudiant %d sur l'évaluation %d: %d/20" % (self.idEtudiant, self.numEvaluation, self.feedback)

    def get_note(self):
        return self.noteEtudiant

    def get_feedback(self):
        return self.feedback

    def note_auto_eval(self):
        return self.noteAutoEval

class Promotion:
    etudiants = []

    def moyenne_promo(self):
        moyennes_etudiants=0
        for etudiant in self.etudiants:
            moyennes_etudiants+=etudiant.moyenne_generale()
        return moyennes_etudiants/len(self.etudiants)

class Groupe(db.Model):
    idGroupe = db.Column(db.Integer, primary_key=True)
    nomGroupe = db.Column(db.String(30))

    def __repr__(self):
        return '<Groupe (%d) %s>' % (self.idGroupe, self.nomGroupe)

class Competence(db.Model):
    numCompetence = db.Column(db.Integer, primary_key=True)
    nomCompetence = db.Column(db.String(30))
    acs = []

    def __repr__(self):
        return "<Compétence (%d) %s>" % (self.numCompetence, self.nomCompetence)

    def ressource_associes(self):
        pass

    def coefficient_ressource(self, ressource):
        pass

    class ACS(db.Model):
        numApprentissage = db.Column(db.String(10), primary_key=True)
        nomApprentissage = db.Column(db.String(30))
        competence = None
        criteres = []

        def ajouter_critere(self, critere):
            self.criteres.append(critere)

        def retirer_critere(self, index):
            self.criteres.pop(index)

        def __repr__(self):
            return "<Apprnetissage (%s) %s>" % (self.numApprentissage, self.nomApprentissage)

    class Critere(db.Model):
        idCritere = db.Column(db.Integer, primary_key=True)
        nomCritere = db.Column(db.String(30))
        baremeCritere = db.Column(db.Double)
        critere_individuel = ""
        notesEtus = []
        notesGroupes = []

        def __repr__(self):
            return "<Critere (%d) %s>" % (self.idCritere, self.nomCritere)

    class NoteCritereEtudiant(db.Model):
        idEtudiant = db.Column(db.Integer)
        idCritere = db.Column(db.Integer)
        note_critere_etudiant = db.Column(db.Integer)

        def __repr__(self):
            return "<Note Etudiant %d>" % self.idEtudiant

    class NoteCritereGroupe(db.Model):
        idGroupe = db.Column(db.Integer)
        idCritere = db.Column(db.Integer)
        note_critere_groupe = db.Column(db.Integer)

        def __repr__(self):
            return "<Note Groupe %d>" % self.idGroupe