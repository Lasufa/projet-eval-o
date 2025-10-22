from .app import db

class Etudiant(db.Model):
    idEtudiant = db.Column(db.Integer, primary_key=True)
    nomEtudiant = db.Column(db.String(30))
    prenomEtudiant = db.Column(db.String(30))
    anneeBUT=db.Column(db.Integer)

    def __repr__(self):
        return '<Etudiant %s %s de la promotion %d>' % (self.nomEtudiant, self.prenomEtudiant, self.anneeBUT)