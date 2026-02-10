from flask_wtf import FlaskForm
from EvalO.model import ObtenirTotal, Recevoir

class BaremeForm(FlaskForm):
    """
    Formulaire READ-ONLY :
    - structure le barème
    - calcule les totaux
    - expose les notes et infos pédagogiques
    """

    def __init__(self, evaluation):
        super().__init__()
        self.evaluation = evaluation
        self.github = evaluation.get_git_demande()

        self.criteres = evaluation.get_relation_critere()
        self.livrables = evaluation.get_relation_livrables()
        self.bonus = evaluation.get_relation_bonus()

        self.criteres_par_competence = self._organiser_criteres()

        self.total_groupe = self._total(('groupe', 'mixte'))
        self.total_individuel = self._total(('individuel', 'mixte'))

    def _organiser_criteres(self):
        organisation = {}

        for critere in self.criteres:
            acs = critere.get_apprentissage_associe()
            if not acs:
                continue

            competence = acs.get_relation_competence()
            if not competence:
                continue

            nom_comp = competence.get_nom_competence()
            num_acs = acs.get_num_apprentissage()

            organisation.setdefault(nom_comp, {})
            organisation[nom_comp].setdefault(num_acs, {
                "description": acs.get_description_apprentissage(),
                "criteres": []
            })

            organisation[nom_comp][num_acs]["criteres"].append(critere)

        return organisation

    def _total(self, individuel: tuple):
        total = 0

        for c in self.criteres:
            if c.get_mode_evaluation() == individuel[0] or c.get_mode_evaluation() == individuel[1]:
                total += c.get_bareme_critere()

        for l in self.livrables:
            if l.get_mode_evaluation() == individuel[0] or l.get_mode_evaluation() == individuel[1]:
                total += l.get_bareme_livrable()

        return total

    def livrables_groupes(self):
        return [l for l in self.livrables if l.get_mode_evaluation() == 'groupe']

    def livrables_mixte(self):
        return [l for l in self.livrables if l.get_mode_evaluation() == 'mixte']

    def livrables_individuels(self):
        return [l for l in self.livrables if l.get_mode_evaluation() == 'individuel']

    def bonus_mixte(self):
        return [b for b in self.bonus if b.get_mode_evaluation() == 'mixte']

    def bonus_groupes(self):
        return [b for b in self.bonus if b.get_mode_evaluation() == 'groupe']

    def bonus_individuels(self):
        return [b for b in self.bonus if b.get_mode_evaluation() == 'individuel']

    def note_finale_etudiant(self, id_etudiant):
        rec = Recevoir.get_one(id_etudiant, self.evaluation.get_num_evaluation())
        return rec.get_note_finale() if rec else None

    def note_auto_eval(self, id_etudiant):
        obt = ObtenirTotal.get_one(id_etudiant, self.evaluation.get_num_evaluation())
        return obt.get_note_auto_eval() if obt else None

    @classmethod
    def note_groupe(cls, groupe):
        return groupe.get_note_groupe() if groupe else None

    def get_nom_ressource(self):
        res = self.evaluation.get_ressource()
        return res.get_nom_ressource() if res else "N/A"

    def get_enseignant(self):
        res = self.evaluation.get_ressource()
        return res.get_relation_enseignant() if res else None

    def choix_note_groupe(self):
        res = self.evaluation.get_ressource()
        return res.ressource_est_en_groupe() if res else False

    def consigne_evaluation(self):
        return self.evaluation.get_description()

    def git_est_demande(self):
        return self.evaluation.get_git_demande()