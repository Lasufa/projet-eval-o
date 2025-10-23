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