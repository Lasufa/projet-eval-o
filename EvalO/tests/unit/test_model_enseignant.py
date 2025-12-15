import pytest
from EvalO.app import db
from EvalO.model.enseignant import Enseignant
from EvalO.model.evaluation import Evaluation
from EvalO.model.groupe import Groupe
from EvalO.model.etudiant import Etudiant
from EvalO.model.grille_note import GrilleNote
from EvalO.model.grille_info import GrilleInfo

def test_enseignant_init():
    ens = Enseignant('Cricri', 'DAL')
    assert ens.nom_enseignant == 'Cricri'
    assert ens.prenom_enseignant == 'DAL'

def test_enseignant_repr(testapp): 
    with testapp.app_context():
        # On crée l’enseignant dans la base pour le récupérer
        ens = Enseignant('Cricri', 'DAL')
        db.session.add(ens)
        db.session.commit()

        fetched = db.session.get(Enseignant, ens.id_enseignant)
        assert fetched is not None
        assert repr(fetched) == '<Enseignant Cricri DAL>'

def test_enseignant_getters(testapp):
    with testapp.app_context():
        ens = Enseignant('Alice', 'Dupont')
        db.session.add(ens)
        db.session.commit()

        fetched = db.session.get(Enseignant, ens.id_enseignant)
        assert fetched.get_id_enseignant() == ens.id_enseignant
        assert fetched.get_nom_enseignant() == 'Alice'
        assert fetched.get_prenom_enseignant() == 'Dupont'

def test_enseignant_methods_callable(testapp):
    with testapp.app_context():
        ens = Enseignant("Bob", "Martin")
        db.session.add(ens)
        db.session.commit()

        evaluation = Evaluation(
            nom_evaluation="Eval1",
            description_evaluation="Desc",
            date_creation="2025-12-15",
            coef_evaluation=1.0,
            git_demande=False,
            id_ressource=1
        )
        groupe = Groupe("GroupeTest", nb_etu_max_groupe=3, num_evaluation=1)
        etudiant = Etudiant("Jean", "Dupont", 2025)
        grille_note = GrilleNote()
        grille_info = GrilleInfo()

        # Vérifie que les méthodes peuvent être appelées sans erreur
        ens.grille_to_bd(grille_note)
        ens.bd_to_grille_groupe(evaluation, groupe)
        ens.bd_to_grille_etu(evaluation, etudiant)
        ens.ajouter_evaluation_simple_bd(evaluation)
        assert isinstance(ens.grille_note_to_bd(), GrilleNote) or ens.grille_note_to_bd() is None
        assert isinstance(ens.grille_info_to_bd(), GrilleInfo) or ens.grille_info_to_bd() is None
