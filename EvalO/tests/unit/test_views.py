from datetime import date
from EvalO.app import db
from EvalO.model.ressource import Ressource
from EvalO.views.etudiant import bareme
from EvalO.views.etudiant.bareme import bareme_evaluation, bareme_apercu

from EvalO.model import (
    Etudiant, Evaluation, Appartenir, Groupe,
    ObtenirCritere, ObtenirCritereGroupe,
    ObtenirLivrable, ObtenirLivrableGroupe,
    ObtenirBonus, ObtenirBonusGroupe,
)

def creer_evaluation():
    etu = Etudiant.query.first()
    res = Ressource("RTest", 2025, False, False, 1)
    db.session.add(res)
    db.session.commit()

    eva = Evaluation(
        nom_evaluation="Eval test",
        description_evaluation="Desc",
        date_creation=date(2026, 1, 1),
        coef_evaluation=1.0,
        git_demande=False,
        id_ressource=res.get_id_ressource(),
    )
    db.session.add(eva)
    db.session.commit()
    return etu, eva

def test_bareme_evaluation(testapp):
    with testapp.app_context():
        etu, eva = creer_evaluation()

        with testapp.test_request_context():
            bareme = bareme_evaluation.__wrapped__(
                id_etudiant=etu.get_id_etudiant(),
                num_evaluation=eva.get_num_evaluation(),
                vue_associee="main_etudiant",
            )
        bareme_str = str(bareme)
        assert "Eval test" in bareme_str
        assert "Barème maximal (Points bruts)" in bareme_str

def test_bareme_apercu(testapp):
    with testapp.app_context():
        etu, eva = creer_evaluation()

        with testapp.test_request_context():
            apercu = bareme_apercu(
                id_etudiant=etu.get_id_etudiant(),
                num_evaluation=eva.get_num_evaluation(),
                vue_associee="main_etudiant",
            )

        apercu_str = str(apercu)
        assert "Eval test" in apercu_str
        assert "Mode de notation" in apercu_str
