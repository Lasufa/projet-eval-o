# from datetime import date
# from hashlib import sha256

# import pytest

# from EvalO import Evaluation, BaremeForm, Livrable, Bonus, LoginEnseignantForm, Enseignant, LoginEtudiantForm
# from EvalO.app import app, db
# from EvalO.model import Groupe, Ressource, Competence, Apprentissage, Etudiant
# from EvalO.forms import (
#     FormLienGit,
#     AutoEvalForm,
#     FeedbackForm,
#     CreerEvaluationForm,
#     NoterEtudiantForm,
#     CreerACSForm,
#     AjouterCritereForm,
#     AjouterLivrableForm,
#     AjouterBonusForm,
#     RejoindreUnGroupeForm,
# )

# # ---------- FIXTURE APP CONTEXT ----------
# @pytest.fixture
# def app_context():
#     app.config['WTF_CSRF_ENABLED'] = False
#     with app.app_context():
#         yield


# # ---------- TESTS SIMPLES (existence des champs) ----------

# def test_form_lien_git(app_context):
#     form = FormLienGit(num_evaluation=1)
#     assert 'lien_git' in form._fields

# def test_auto_eval_form(app_context):
#     form = AutoEvalForm()
#     assert 'note' in form._fields

# def test_feedback_form(app_context):
#     form = FeedbackForm()
#     assert 'feedback' in form._fields

# def test_ajouter_livrable_form(app_context):
#     form = AjouterLivrableForm()
#     print(form._fields)
#     assert 'nom_livrable' in form._fields
#     assert 'nbr_points_livrable' in form._fields
#     assert 'mode_eval' in form._fields

# def test_ajouter_bonus_form(app_context):
#     form = AjouterBonusForm()
#     assert 'nom_bonus' in form._fields
#     assert 'nbr_points_bonus' in form._fields
#     assert 'mode_eval' in form._fields

# def test_rejoindre_un_groupe_form(app_context, monkeypatch):
#     # Mock liste_groupe pour éviter une vraie DB query
#     monkeypatch.setattr(Groupe, 'liste_groupe', lambda num_eval: [(1, 'Groupe 1')])
#     form = RejoindreUnGroupeForm(num_evaluation=1)
#     assert 'nom_groupe' in form._fields
#     assert form.nom_groupe.choices == [(1, 'Groupe 1')]


# # ---------- TESTS AVEC MOCK DES FONCTIONS tools ----------

# def test_creer_evaluation_form(monkeypatch, app_context):
#     monkeypatch.setattr(Ressource, 'liste_ressource', lambda promo: [('1', 'Ressource 1')])
#     form = CreerEvaluationForm(promo_cible=2024)
#     assert form.combo_box_ressource.choices == [('1', 'Ressource 1')]

# def test_noter_etudiant_form(monkeypatch, app_context):
#     monkeypatch.setattr(Etudiant, 'liste_etudiant', lambda promo, retirer: [(1, 'Alice')])
#     form = NoterEtudiantForm(promo_cible=2024, etudiants_a_retirer=[])
#     assert form.combo_box_etudiant.choices == [(1, 'Alice')]

# def test_creer_acs_form(monkeypatch, app_context):
#     monkeypatch.setattr(Competence, 'liste_competences', lambda: [('1', 'Comp 1')])
#     form = CreerACSForm()
#     assert form.combo_box_competences.choices == [('1', 'Comp 1')]

# def test_ajouter_critere_form(monkeypatch, app_context):
#     monkeypatch.setattr(Competence, 'liste_competences', lambda: [('1', 'Comp 1')])
#     monkeypatch.setattr(Apprentissage, 'liste_acs', lambda: [('1', 'ACS 1')])
#     form = AjouterCritereForm()
#     assert len(form.acs_associe.choices) == 0 # On init les acs_associe à une liste vide


# # ---------- TESTS DE VALIDATION ET DATA ----------

# def test_form_lien_git_data(app_context):
#     form = FormLienGit(num_evaluation=1, lien_git="https://github.com/test")
#     form.lien_git.data = "https://github.com/test"
#     assert form.lien_git.data == "https://github.com/test"
#     assert form.validate()

# def test_rejoindre_un_groupe_form_data(app_context, monkeypatch):
#     monkeypatch.setattr(Groupe, 'liste_groupe', lambda num_eval: [(1, 'Groupe 1')])
#     form = RejoindreUnGroupeForm(num_evaluation=1)
#     form.nom_groupe.data = 1
#     assert isinstance(form.nom_groupe.data, int)
#     assert form.validate()

# def test_bareme_form(app_context):
#     ressource=Ressource("Test ressource", 1, False, False, 2)
#     db.session.add(ressource)
#     db.session.commit()
#     eval1 = Evaluation("DS1", "Description DS1", date(2025, 11, 5), 1, False, ressource.get_id_ressource())
#     db.session.add(eval1)
#     db.session.commit()
#     livrable_mixte1=Livrable(1, "toto", 2, eval1.get_num_evaluation(), "mixte")
#     livrable_mixte2=Livrable(2, "toto2", 3, eval1.get_num_evaluation(), "mixte")
#     livrable_individuel=Livrable(3, "toto3", 1, eval1.get_num_evaluation(), "individuel")
#     db.session.add_all([livrable_mixte1, livrable_mixte2, livrable_individuel])

#     bonus_individuel1=Bonus(1, "bonus test1", 2, eval1.get_num_evaluation(), "individuel")
#     bonus_individuel2=Bonus(2, "bonus test2", 1, eval1.get_num_evaluation(), "individuel")
#     bonus_groupe=Bonus(3, "bonus groupe", 2, eval1.get_num_evaluation(), "groupe")
#     db.session.add_all([bonus_individuel1, bonus_individuel2, bonus_groupe])
#     db.session.commit()

#     form=BaremeForm(eval1)

#     assert form.get_evaluation()==eval1

#     assert len(form.livrables_groupes())==0
#     assert len(form.livrables_individuels())==1
#     assert len(form.livrables_mixte())==2

#     assert len(form.bonus_groupes())==1
#     assert len(form.bonus_individuels())==2
#     assert len(form.bonus_mixte())==0

# def test_login_form(app_context):
#     with app.test_request_context():
#         form_enseignant=LoginEnseignantForm()
#         m = sha256()
#         m.update("1234".encode())
#         password = m.hexdigest()
#         enseignant=Enseignant("Cricri", "DAL", password)
#         enseignant.add()
#         db.session.commit()

#         form_enseignant.set_nom_enseignant("Cricri")
#         form_enseignant.set_mot_de_passe("1234")

#         assert form_enseignant.get_authenticated_enseignant() is not None

#         form_enseignant.set_nom_enseignant("abcd")
#         assert form_enseignant.get_authenticated_enseignant() is None

#         form_etudiant=LoginEtudiantForm()
#         etudiant=Etudiant("Toto", "Titi", 2, password)
#         etudiant.add()
#         db.session.commit()

#         form_etudiant.set_nom_etudiant("Toto")
#         form_etudiant.set_mot_de_passe("1234")

#         assert form_etudiant.get_authenticated_etudiant() is not None

#         form_etudiant.set_nom_etudiant("abcd")
#         assert form_etudiant.get_authenticated_etudiant() is None