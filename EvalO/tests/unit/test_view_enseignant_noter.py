from EvalO.app import app
from EvalO.views.enseignant.noter import *
from datetime import date
from unittest.mock import MagicMock, patch

def test_update_grille():
    """Teste le premier if de update_grille: aucune donnée JSON reçue."""
    with app.test_request_context(
        "/update_grille", method="POST", data="null", content_type="application/json"
    ):
        response = update_grille.__wrapped__()

    assert response.status_code == 200
    assert response.get_json() == {"success": False}

def test_donner_note_final_individuel(testapp):
    with testapp.app_context():
        res = Ressource("SAE Test", 2, True, False, 1)
        db.session.add(res)
        db.session.commit()

        evaluation = Evaluation("Eval Test", "desc", date.today(), 1, False, res.id_ressource)
        db.session.add(evaluation)
        db.session.commit()
        num_eval = evaluation.get_num_evaluation()

        db.session.add(ObtenirTotal(id_etudiant=1, num_evaluation=num_eval, note_etu=10))
        db.session.commit()

        with testapp.test_request_context(
            f"/professeur/noter-sae-individuel/{num_eval}/etudiant/1/note-final",
            method="POST",
        ):
            with patch("EvalO.views.enseignant.noter.BaremeForm") as MockBaremeForm:
                mock_bareme = MagicMock()
                mock_bareme.total_individuel = 20
                MockBaremeForm.return_value = mock_bareme

                response = donner_note_final_individuel.__wrapped__(
                    num_evaluation=num_eval, id_etudiant=1
                )

        recevoir = Recevoir.get_one(1, num_eval)

    assert response.status_code == 302
    assert f"/professeur/noter-etudiant-SAE/menu/{num_eval}" in response.location
    assert recevoir is not None
    assert recevoir.get_note_finale() == 10

def test_donner_note_final_individuel_exception(testapp):
    with testapp.app_context():
        res = Ressource("SAE Test", 2, True, False, 1)
        db.session.add(res)
        db.session.commit()

        evaluation = Evaluation("Eval Test", "desc", date.today(), 1, False, res.id_ressource)
        db.session.add(evaluation)
        db.session.commit()
        num_eval = evaluation.get_num_evaluation()

        db.session.add(ObtenirTotal(id_etudiant=1, num_evaluation=num_eval, note_etu=10))
        db.session.commit()

        with testapp.test_request_context(
            f"/professeur/noter-sae-individuel/{num_eval}/etudiant/1/note-final",
            method="POST",
        ):
            with patch("EvalO.views.enseignant.noter.BaremeForm") as MockBaremeForm, \
                 patch("EvalO.views.enseignant.noter.db.session.commit", side_effect=Exception("db error")):
                mock_bareme = MagicMock()
                mock_bareme.total_individuel = 20
                MockBaremeForm.return_value = mock_bareme

                response = donner_note_final_individuel.__wrapped__(
                    num_evaluation=num_eval, id_etudiant=1
                )

        recevoir = Recevoir.get_one(1, num_eval)

    assert response.status_code == 302
    assert f"/professeur/noter-etudiant-SAE/menu/{num_eval}" in response.location
    assert recevoir is None

def test_donner_note_final_SAE_groupe(testapp):
    with testapp.app_context():
        res = Ressource("SAE Test", 2, True, False, 1)
        db.session.add(res)
        db.session.commit()

        evaluation = Evaluation("Eval Test", "desc", date.today(), 1, False, res.id_ressource)
        db.session.add(evaluation)
        db.session.commit()
        num_eval = evaluation.get_num_evaluation()

        groupe = Groupe("Groupe Test", 2, num_eval, note_groupe=10)
        db.session.add(groupe)
        db.session.commit()

        appartenir = Appartenir(id_groupe=groupe.id_groupe, id_etudiant=1)
        db.session.add(appartenir)
        db.session.commit()

        db.session.add(ObtenirTotal(id_etudiant=1, num_evaluation=num_eval, note_etu=10))
        db.session.commit()

        with testapp.test_request_context(
            f"/professeur/noter-sae-groupe/{num_eval}/groupe/{groupe.id_groupe}/etudiant/1/type-notation/individuelle",
            method="POST",
        ):
            with patch("EvalO.views.enseignant.noter.BaremeForm") as MockBaremeForm, \
                 patch("EvalO.views.enseignant.noter.current_user", new_callable=MagicMock) as MockCurrentUser:
                mock_bareme = MagicMock()
                mock_bareme.total_individuel = 20
                mock_bareme.total_groupe = 20
                MockBaremeForm.return_value = mock_bareme
                MockCurrentUser.get_id_enseignant.return_value = 1

                response = donner_note_final_SAE_groupe.__wrapped__(
                    num_evaluation=num_eval,
                    type_notation="individuelle",
                    id_etudiant=1,
                    id_groupe=groupe.id_groupe,
                )

        recevoir = Recevoir.get_one(1, num_eval)

    assert response.status_code == 302
    assert f"/professeur/noter-sae-groupe/{num_eval}" in response.location
    assert recevoir is not None
    assert recevoir.get_note_finale() == 10


def test_donner_note_final_SAE_groupe_exception(testapp):
    with testapp.app_context():
        res = Ressource("SAE Test", 2, True, False, 1)
        db.session.add(res)
        db.session.commit()

        evaluation = Evaluation("Eval Test", "desc", date.today(), 1, False, res.id_ressource)
        db.session.add(evaluation)
        db.session.commit()
        num_eval = evaluation.get_num_evaluation()

        groupe = Groupe("Groupe Test", 2, num_eval, note_groupe=10)
        db.session.add(groupe)
        db.session.commit()

        appartenir = Appartenir(id_groupe=groupe.id_groupe, id_etudiant=1)
        db.session.add(appartenir)
        db.session.commit()

        db.session.add(ObtenirTotal(id_etudiant=1, num_evaluation=num_eval, note_etu=10))
        db.session.commit()

        with testapp.test_request_context(
            f"/professeur/noter-sae-groupe/{num_eval}/groupe/{groupe.id_groupe}/etudiant/1/type-notation/individuelle",
            method="POST",
        ):
            with patch("EvalO.views.enseignant.noter.BaremeForm") as MockBaremeForm, \
                 patch("EvalO.views.enseignant.noter.current_user", new_callable=MagicMock) as MockCurrentUser, \
                 patch("EvalO.views.enseignant.noter.db.session.commit", side_effect=Exception("db error")):
                mock_bareme = MagicMock()
                mock_bareme.total_individuel = 20
                mock_bareme.total_groupe = 20
                MockBaremeForm.return_value = mock_bareme
                MockCurrentUser.get_id_enseignant.return_value = 1

                response = donner_note_final_SAE_groupe.__wrapped__(
                    num_evaluation=num_eval,
                    type_notation="individuelle",
                    id_etudiant=1,
                    id_groupe=groupe.id_groupe,
                )

        recevoir = Recevoir.get_one(1, num_eval)

    assert response.status_code == 302
    assert f"/professeur/noter-sae-groupe/{num_eval}" in response.location
    assert recevoir is None

def test_noter_grille_SAE_individuel(testapp):
    """Teste le rendu de la vue noter_grille_sae_individuel sans passer par le décorateur d'authentification."""
    with testapp.app_context():
        # Créer une évaluation et un étudiant pour le test
        res = Ressource("SAE Test", 2, True, False, 1)
        db.session.add(res)
        db.session.commit()
        evaluation = Evaluation("Eval Test", "desc", date.today(), 1, False, res.id_ressource)
        db.session.add(evaluation)
        db.session.commit()
        num_eval = evaluation.get_num_evaluation()
        recevoir = Recevoir(id_etudiant=1, num_evaluation=num_eval, note_finale=10)
        db.session.add(recevoir)
        db.session.commit()

        with testapp.test_request_context(f"/professeur/noter-grille-sae-individuel/{num_eval}/etudiant/1"):
            with patch("EvalO.views.enseignant.noter.BaremeForm") as MockBaremeForm, \
                 patch("EvalO.views.enseignant.noter.render_template", return_value="ok") as mock_render:
                mock_bareme = MagicMock()
                mock_bareme.total_individuel = 20
                MockBaremeForm.return_value = mock_bareme

                response = noter_grille_SAE_individuel.__wrapped__(num_evaluation=num_eval, id_etudiant=1)
                assert mock_render.called

    assert response == "ok"

def test_noter_grille_SAE_individuel_else_redirect(testapp):
    """Teste la branche else (id_etudiant=None) avec formulaire non valide."""
    with testapp.app_context():
        res = Ressource("SAE Test", 2, True, False, 1)
        db.session.add(res)
        db.session.commit()
        evaluation = Evaluation("Eval Test", "desc", date.today(), 1, False, res.id_ressource)
        db.session.add(evaluation)
        db.session.commit()
        num_eval = evaluation.get_num_evaluation()

        with testapp.test_request_context(f"/professeur/noter-sae-individuel/{num_eval}", method="GET"):
            with patch("EvalO.views.enseignant.noter.ChoisirEtudiantForm") as MockChoisirEtudiantForm:
                mock_form = MagicMock()
                mock_form.validate_on_submit.return_value = False
                MockChoisirEtudiantForm.return_value = mock_form

                response = noter_grille_SAE_individuel.__wrapped__(
                    num_evaluation=num_eval, id_etudiant=None
                )

    assert response.status_code == 302
    assert f"/professeur/noter-etudiant-SAE/menu/{num_eval}" in response.location

def test_noter_grille_SAE_groupe(testapp):
    """Teste le rendu de la vue noter_grille_sae_groupe sans passer par le décorateur d'authentification."""
    with testapp.app_context():
        # Créer une évaluation et un groupe pour le test
        res = Ressource("SAE Test", 2, True, False, 1)
        db.session.add(res)
        db.session.commit()
        evaluation = Evaluation("Eval Test", "desc", date.today(), 1, False, res.id_ressource)
        db.session.add(evaluation)
        db.session.commit()
        num_eval = evaluation.get_num_evaluation()
        groupe = Groupe("Groupe Test", 2, num_eval)
        db.session.add(groupe)
        db.session.commit()
        appartenir = Appartenir(id_groupe=groupe.id_groupe, id_etudiant=1)
        db.session.add(appartenir)
        db.session.commit()

        with testapp.test_request_context(f"/professeur/noter-grille-sae-groupe/{num_eval}/groupe/{groupe.id_groupe}"):
            with patch("EvalO.views.enseignant.noter.render_template", return_value="ok") as mock_render:
                response = noter_grille_SAE_groupe.__wrapped__(num_evaluation=num_eval, id_groupe=groupe.id_groupe)
                assert mock_render.called

    assert response == "ok"

def test_noter_etudiant_menu_SAE_individuel(testapp):
    """Teste le rendu de la vue noter_etudiant_menu_SAE_individuel sans passer par le décorateur d'authentification."""
    with testapp.app_context():
        # Créer une évaluation et un étudiant pour le test
        res = Ressource("SAE Test", 2, True, False, 1)
        db.session.add(res)
        db.session.commit()
        evaluation = Evaluation("Eval Test", "desc", date.today(), 1, False, res.id_ressource)
        db.session.add(evaluation)
        db.session.commit()
        num_eval = evaluation.get_num_evaluation()
        recevoir = Recevoir(id_etudiant=1, num_evaluation=num_eval)
        db.session.add(recevoir)
        db.session.commit()

        with testapp.test_request_context(f"/professeur/noter-etudiant-SAE/menu/{num_eval}"):
            response = noter_etudiant_menu_SAE_individuel(num_evaluation=num_eval)

    assert isinstance(response, str)
    assert "Eval Test" in response
    assert "Etudiant" in response

def test_noter_etudiants_menu_SAE_groupe(testapp):
    """Teste le rendu de la vue noter_etudiants_menu_SAE_groupe sans passer par le décorateur d'authentification."""
    with testapp.app_context():
        # Créer une évaluation et un groupe pour le test
        res = Ressource("SAE Test", 2, True, False, 1)
        db.session.add(res)
        db.session.commit()
        evaluation = Evaluation("Eval Test", "desc", date.today(), 1, False, res.id_ressource)
        db.session.add(evaluation)
        db.session.commit()
        num_eval = evaluation.get_num_evaluation()
        groupe = Groupe("Groupe Test", 2, num_eval)
        db.session.add(groupe)
        db.session.commit()
        appartenir = Appartenir(id_groupe=groupe.id_groupe, id_etudiant=1)
        db.session.add(appartenir)
        db.session.commit()

        with testapp.test_request_context(f"/professeur/noter-etudiants-SAE/menu/{num_eval}"):
            response = noter_etudiants_menu_SAE_groupe.__wrapped__(num_evaluation=num_eval)

    assert isinstance(response, str)
    assert "Eval Test" in response
    assert "Groupe" in response


def test_insert_note(testapp):
    """Teste le comportement de insert_note avec des données valides."""
    with testapp.app_context():
        # Créer une évaluation et un étudiant pour le test
        res = Ressource("SAE Test", 2, True, False, 1)
        db.session.add(res)
        db.session.commit()
        evaluation = Evaluation("Eval Test", "desc", date.today(), 1, False, res.id_ressource)
        db.session.add(evaluation)
        db.session.commit()
        num_eval = evaluation.get_num_evaluation()

        with testapp.test_request_context(
            f"/noter-etudiant/ajouter/{num_eval}", method="POST"
        ):
            with patch("EvalO.views.enseignant.noter.NoterEtudiantForm") as MockForm:
                mock_form = MagicMock()
                mock_form.validate_on_submit.return_value = True
                mock_form.is_submitted.return_value = True
                mock_form.get_note.return_value = 15
                mock_form.get_combo_box_etudiant.return_value = 1
                MockForm.return_value = mock_form

                response = insert_note.__wrapped__(num_evaluation=num_eval)

        recevoir_db = Recevoir.get_one(1, num_eval)

    assert response.status_code == 302
    assert f"/professeur/noter-etudiant/{num_eval}" in response.location
    assert recevoir_db is not None
    assert recevoir_db.get_note_finale() == 15

def test_insert_note_groupe(testapp):
    """Teste le comportement de insert_note_groupe avec des données valides."""
    with testapp.app_context():
        # Créer une évaluation et un groupe pour le test
        res = Ressource("SAE Test", 2, True, False, 1)
        db.session.add(res)
        db.session.commit()
        evaluation = Evaluation("Eval Test", "desc", date.today(), 1, False, res.id_ressource)
        db.session.add(evaluation)
        db.session.commit()
        groupe = Groupe("Groupe Test", 2, evaluation.get_num_evaluation())  
        db.session.add(groupe)
        db.session.commit()
        num_eval = evaluation.get_num_evaluation()
        etudiant = Etudiant("Test", "Eleve", 2, "1234")
        db.session.add(etudiant)
        db.session.commit()

        db.session.add(Appartenir(id_etudiant=etudiant.get_id_etudiant(), id_groupe=groupe.id_groupe))
        db.session.commit()

        with testapp.test_request_context(
            f"/noter-groupe/ajouter/{num_eval}", method="POST"
        ):
            with patch("EvalO.views.enseignant.noter.NoterGroupeForm") as MockForm:
                mock_form = MagicMock()
                mock_form.validate_on_submit.return_value = True
                mock_form.is_submitted.return_value = True
                mock_form.get_note.return_value = 15
                mock_form.get_combo_box_groupe.return_value = groupe.id_groupe
                MockForm.return_value = mock_form

                response = insert_note_groupe.__wrapped__(num_evaluation=num_eval)

        recevoir_db = Recevoir.get_one(etudiant.get_id_etudiant(), num_eval)

    assert response.status_code == 302
    assert f"/professeur/noter-groupe/{num_eval}" in response.location
    assert recevoir_db is not None
    assert recevoir_db.get_note_finale() == 15

def test_erase_note_simple(testapp):
    """Teste le comportement de erase_note avec des données valides."""
    with testapp.app_context():
        # Créer une évaluation et un étudiant pour le test
        res = Ressource("SAE Test", 2, True, False, 1)
        db.session.add(res)
        db.session.commit()
        evaluation = Evaluation("Eval Test", "desc", date.today(), 1, False, res.id_ressource)
        db.session.add(evaluation)
        db.session.commit()
        num_eval = evaluation.get_num_evaluation()
        recevoir = Recevoir(id_etudiant=1, num_evaluation=num_eval, note_finale=15)
        db.session.add(recevoir)
        db.session.commit()

        with testapp.test_request_context(f"/professeur/noter-etudiant-SAE/menu/{num_eval}"):
            response = erase_note_simple.__wrapped__(num_evaluation=num_eval, id_etudiant=1)
        recevoir_db = Recevoir.get_one(1, num_eval)

    assert response.status_code == 302
    assert f"/professeur/noter-etudiant/{num_eval}" in response.location
    assert recevoir_db is None

def test_noter_etudiant(testapp):
    """Teste le rendu de la vue noter_etudiant_menu sans passer par le décorateur d'authentification."""
    with testapp.app_context():
        # Créer une évaluation et un étudiant pour le test
        res = Ressource("SAE Test", 2, True, False, 1)
        db.session.add(res)
        db.session.commit()
        evaluation = Evaluation("Eval Test", "desc", date.today(), 1, False, res.id_ressource)
        db.session.add(evaluation)
        db.session.commit()
        num_eval = evaluation.get_num_evaluation()
        recevoir = Recevoir(id_etudiant=1, num_evaluation=num_eval)
        db.session.add(recevoir)
        db.session.commit()

        with testapp.test_request_context(f"/professeur/noter-etudiant/{num_eval}"):
            response = noter_etudiant.__wrapped__(num_evaluation=num_eval)

    assert isinstance(response, str)
    assert "Eval Test" in response
    assert "Etudiant" in response

def test_noter_groupe(testapp):
    """Teste le rendu de la vue noter_groupe_menu sans passer par le décorateur d'authentification."""
    with testapp.app_context():
        # Créer une évaluation et un groupe pour le test
        res = Ressource("SAE Test", 2, True, False, 1)
        db.session.add(res)
        db.session.commit()
        evaluation = Evaluation("Eval Test", "desc", date.today(), 1, False, res.id_ressource)
        db.session.add(evaluation)
        db.session.commit()
        num_eval = evaluation.get_num_evaluation()
        groupe = Groupe("Groupe Test", 2, num_eval)
        db.session.add(groupe)
        db.session.commit()
        appartenir = Appartenir(id_groupe=groupe.id_groupe, id_etudiant=1)
        db.session.add(appartenir)
        db.session.commit()

        with testapp.test_request_context(f"/professeur/noter-groupe/{num_eval}"):
            response = noter_groupe.__wrapped__(num_evaluation=num_eval)

    assert isinstance(response, str)
    assert "Eval Test" in response
    assert "Groupe" in response

def test_submit_feedback(testapp):
    """Teste le comportement de submit_feedback avec des données valides."""
    with testapp.app_context():
        # Créer une évaluation et un étudiant pour le test
        res = Ressource("SAE Test", 2, True, False, 1)
        db.session.add(res)
        db.session.commit()
        evaluation = Evaluation("Eval Test", "desc", date.today(), 1, False, res.id_ressource)
        db.session.add(evaluation)
        db.session.commit()
        num_eval = evaluation.get_num_evaluation()
        recevoir = Recevoir(id_etudiant=1, num_evaluation=num_eval)
        db.session.add(recevoir)
        db.session.commit()

        with testapp.test_request_context(
            f"/feedback/submit/{num_eval}/etudiant/1", method="POST"
        ):
            with patch('EvalO.views.enseignant.noter.FeedbackForm') as MockForm:
                mock_form = MagicMock()
                mock_form.validate_on_submit.return_value = True
                mock_form.get_feedback.return_value = "F c'est pas bon"
                MockForm.return_value = mock_form

                response = submit_feedback.__wrapped__(num_evaluation=num_eval, id_etudiant=1)

    assert response.status_code == 302

def test_submit_feedback_invalide(testapp):
    """Teste le comportement de submit_feedback avec des données invalides."""
    with testapp.app_context():
        # Créer une évaluation et un étudiant pour le test
        res = Ressource("SAE Test", 2, True, False, 1)
        db.session.add(res)
        db.session.commit()
        evaluation = Evaluation("Eval Test", "desc", date.today(), 1, False, res.id_ressource)
        db.session.add(evaluation)
        db.session.commit()
        num_eval = evaluation.get_num_evaluation()
        recevoir = Recevoir(id_etudiant=1, num_evaluation=num_eval)
        db.session.add(recevoir)
        db.session.commit()

        with testapp.test_request_context(
            f"/feedback/submit/{num_eval}/etudiant/1", method="POST"
        ):
            with patch('EvalO.views.enseignant.noter.FeedbackForm') as MockForm:
                mock_form = MagicMock()
                mock_form.validate_on_submit.return_value = False
                MockForm.return_value = mock_form

                response = submit_feedback.__wrapped__(num_evaluation=num_eval, id_etudiant=1)

        recevoir_db = Recevoir.get_one(1, num_eval)

    assert response.status_code == 302
    assert f"/professeur/noter-etudiant/{num_eval}" in response.location
    assert recevoir_db.get_feedback() is None

def test_noter_evaluation_menu(testapp):
    """Teste le rendu de la vue sans passer par le décorateur d'authentification."""
    with testapp.app_context():
        # Créer une ressource pour le test
        res = Ressource("SAE Test", 2, True, False, 1)
        db.session.add(res)
        db.session.commit()

        with testapp.test_request_context('/professeur/noter-evaluation/2'):
            response = noter_evaluation_menu.__wrapped__(promo_cible = 2)
            assert isinstance(response, str)
            assert "SAE Test" in response
            assert "BUT-2" in response
