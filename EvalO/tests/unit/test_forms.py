import pytest
from EvalO.app import app
from EvalO.model import Groupe, Ressource, Competence, Apprentissage, Etudiant
from EvalO.forms import (
    FormLienGit,
    AutoEvalForm,
    FeedbackForm,
    CreerEvaluationForm,
    NoterEtudiantForm,
    CreerSaeForm,
    CreerACSForm,
    AjouterCritereForm,
    AjouterLivrableForm,
    AjouterBonusForm,
    RejoindreUnGroupeForm,
)

# ---------- FIXTURE APP CONTEXT ----------
@pytest.fixture
def app_context():
    app.config['WTF_CSRF_ENABLED'] = False
    with app.app_context():
        yield


# ---------- TESTS SIMPLES (existence des champs) ----------

def test_form_lien_git(app_context):
    form = FormLienGit(num_evaluation=1)
    assert 'lien_git' in form._fields

def test_auto_eval_form(app_context):
    form = AutoEvalForm()
    assert 'note' in form._fields

def test_feedback_form(app_context):
    form = FeedbackForm()
    assert 'feedback' in form._fields

def test_ajouter_livrable_form(app_context):
    form = AjouterLivrableForm()
    assert 'nom_livrable' in form._fields
    assert 'nbr_points_livrable' in form._fields
    assert 'checkbox_en_groupe' in form._fields

def test_ajouter_bonus_form(app_context):
    form = AjouterBonusForm()
    assert 'nom_bonus' in form._fields
    assert 'nbr_points_bonus' in form._fields
    assert 'checkbox_en_groupe' in form._fields

def test_ajouter_description_sae_form(app_context):
    pass
    #form = AjouterDescriptionSAEForm()
    #assert 'description' in form._fields

def test_rejoindre_un_groupe_form(app_context, monkeypatch):
    # Mock liste_groupe pour éviter une vraie DB query
    monkeypatch.setattr(Groupe, 'liste_groupe', lambda num_eval: [(1, 'Groupe 1')])
    form = RejoindreUnGroupeForm(num_evaluation=1)
    assert 'nom_groupe' in form._fields
    assert form.nom_groupe.choices == [(1, 'Groupe 1')]


# ---------- TESTS AVEC MOCK DES FONCTIONS tools ----------

def test_creer_evaluation_form(monkeypatch, app_context):
    monkeypatch.setattr(Ressource, 'liste_ressource', lambda promo: [('1', 'Ressource 1')])
    form = CreerEvaluationForm(promo_cible=2024)
    assert form.combo_box_ressource.choices == [('1', 'Ressource 1')]

def test_noter_etudiant_form(monkeypatch, app_context):
    monkeypatch.setattr(Etudiant, 'liste_etudiant', lambda promo, retirer: [(1, 'Alice')])
    form = NoterEtudiantForm(promo_cible=2024, etudiants_a_retirer=[])
    assert form.combo_box_etudiant.choices == [(1, 'Alice')]

def test_creer_sae_form(monkeypatch, app_context):
    pass
    #monkeypatch.setattr(Ressource, 'liste_ressource', lambda promo: [('2', 'Ressource SAE')])
    #form = CreerSaeForm(promo_cible=2024)
    #assert form.combo_box_ressource.choices == [('2', 'Ressource SAE')]

def test_rechercher_acs_form(monkeypatch, app_context):
    pass
    #monkeypatch.setattr('EvalO.forms.liste_acs', lambda: [('1', 'ACS 1')])
    #form = RechercherACSForm()
    #assert form.combo_box_acs.choices == [('1', 'ACS 1')]

def test_creer_acs_form(monkeypatch, app_context):
    monkeypatch.setattr(Competence, 'liste_competences', lambda: [('1', 'Comp 1')])
    form = CreerACSForm()
    assert form.combo_box_competences.choices == [('1', 'Comp 1')]

def test_ajouter_critere_form(monkeypatch, app_context):
    monkeypatch.setattr(Apprentissage, 'liste_acs', lambda: [('1', 'ACS 1')])
    form = AjouterCritereForm()
    assert form.acs_associe.choices == [('1', 'ACS 1')]


# ---------- TESTS DE VALIDATION ET DATA ----------

def test_form_lien_git_data(app_context):
    form = FormLienGit(num_evaluation=1, lien_git="https://github.com/test")
    form.lien_git.data = "https://github.com/test"
    assert form.lien_git.data == "https://github.com/test"
    assert form.validate()

def test_rejoindre_un_groupe_form_data(app_context, monkeypatch):
    monkeypatch.setattr(Groupe, 'liste_groupe', lambda num_eval: [(1, 'Groupe 1')])
    form = RejoindreUnGroupeForm(num_evaluation=1)
    form.nom_groupe.data = 1
    assert isinstance(form.nom_groupe.data, int)
    assert form.validate()
