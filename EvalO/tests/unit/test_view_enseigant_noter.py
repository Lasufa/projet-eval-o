from EvalO.app import db
from EvalO.views.enseignant.noter import *
from EvalO.model import *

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
