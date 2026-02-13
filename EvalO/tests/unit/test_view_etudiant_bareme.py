# from datetime import date
# from EvalO.app import db
# from EvalO.views.etudiant import bareme
# from EvalO.views.etudiant.bareme import bareme_evaluation, bareme_apercu

# from EvalO.model import (
#     Etudiant, Evaluation, Appartenir, Groupe,
#     Competence, Apprentissage, Critere,
#     Livrable, Bonus, Recevoir, ObtenirTotal,
#     ObtenirCritere, ObtenirCritereGroupe,
#     ObtenirLivrable, ObtenirLivrableGroupe,
#     ObtenirBonus, ObtenirBonusGroupe, Ressource
# )

# def creer_evaluation_simple():
#     etu = Etudiant.query.first()
#     res = Ressource("RTest", 2025, False, False, 1)
#     db.session.add(res)
#     db.session.commit()

#     eva = Evaluation(
#         nom_evaluation="Eval test",
#         description_evaluation="Desc",
#         date_creation=date(2026, 1, 1),
#         coef_evaluation=1.0,
#         git_demande=False,
#         id_ressource=res.get_id_ressource(),
#     )
#     db.session.add(eva)
#     db.session.commit()
#     return etu, eva


# def creer_evaluation_complete():
#     etu = Etudiant.query.first()
#     res = Ressource("RTest", 2025, False, False, 1)
#     db.session.add(res)
#     db.session.commit()

#     eva = Evaluation(
#         nom_evaluation="Eval test",
#         description_evaluation="Desc",
#         date_creation=date(2026, 1, 1),
#         coef_evaluation=1.0,
#         git_demande=False,
#         id_ressource=res.get_id_ressource(),
#     )
#     db.session.add(eva)
#     db.session.commit()

#     # Compétence + Apprentissage (nécessaires pour les critères)
#     comp = Competence.query.first()
#     acs = Apprentissage("A1", "Optimiser le modèle", comp.get_num_competence())
#     db.session.add(acs)
#     db.session.commit()

#     # Critère mixte
#     crit = Critere(1, "Lisibilité", 10.0, "mixte", "A1", eva.get_num_evaluation())
#     db.session.add(crit)
#     db.session.commit()

#     # Livrable mixte
#     liv = Livrable(1, "Compte rendu", 20.0, eva.get_num_evaluation(), "mixte")
#     db.session.add(liv)
#     db.session.commit()

#     # Bonus mixte
#     bon = Bonus(1, "Participation", 5.0, eva.get_num_evaluation(), "mixte")
#     db.session.add(bon)
#     db.session.commit()

#     # Groupe + appartenance
#     grp = Groupe("GroupeTest", 5, eva.get_num_evaluation())
#     db.session.add(grp)
#     db.session.commit()

#     app = Appartenir(etu.get_id_etudiant(), grp.get_id_groupe())
#     db.session.add(app)
#     db.session.commit()

#     # Notes individuelles
#     oc = ObtenirCritere(etu.get_id_etudiant(), crit.get_id_critere(), 7.0, eva.get_num_evaluation())
#     db.session.add(oc)

#     ol = ObtenirLivrable(etu.get_id_etudiant(), liv.get_id_livrable(), 18.0)
#     db.session.add(ol)

#     ob = ObtenirBonus(etu.get_id_etudiant(), bon.get_id_bonus(), 3.0)
#     db.session.add(ob)

#     # Notes de groupe
#     ocg = ObtenirCritereGroupe(grp.get_id_groupe(), crit.get_id_critere(), 8.0, eva.get_num_evaluation())
#     db.session.add(ocg)

#     olg = ObtenirLivrableGroupe(grp.get_id_groupe(), liv.get_id_livrable(), 19.0)
#     db.session.add(olg)

#     obg = ObtenirBonusGroupe(grp.get_id_groupe(), bon.get_id_bonus(), 4.0)
#     db.session.add(obg)

#     # Note finale + auto-évaluation
#     rec = Recevoir(etu.get_id_etudiant(), eva.get_num_evaluation(), 15.0)
#     db.session.add(rec)

#     ot = ObtenirTotal(etu.get_id_etudiant(), eva.get_num_evaluation(), 15.0, None, 14.0)
#     db.session.add(ot)

#     db.session.commit()
#     return etu, eva


# # ────────────────────────────────────────────
# # Tests existants (évaluation sans données)
# # ────────────────────────────────────────────

# def test_bareme_evaluation(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_simple()
#         with testapp.test_request_context():
#             bareme = bareme_evaluation.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=eva.get_num_evaluation(),
#                 vue_associee="main_etudiant",
#             )
#         bareme_str = str(bareme)
#         assert "Eval test" in bareme_str
#         assert "Barème maximal (Points bruts)" in bareme_str

# def test_bareme_apercu(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_simple()

#         with testapp.test_request_context():
#             apercu = bareme_apercu(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=eva.get_num_evaluation(),
#                 vue_associee="main_etudiant",
#             )

#         apercu_str = str(apercu)
#         assert "Eval test" in apercu_str
#         assert "Mode de notation" in apercu_str

# def test_bareme_evaluation_evaluation_introuvable(testapp):
#     with testapp.app_context():
#         etu = Etudiant.query.first()
#         with testapp.test_request_context():
#             response = bareme_evaluation.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=1000,
#                 vue_associee="main_page",
#             )
#         assert response.status_code == 302


# def test_bareme_evaluation_etudiant_introuvable(testapp):
#     with testapp.app_context():
#         _, eva = creer_evaluation_simple()
#         with testapp.test_request_context():
#             response = bareme_evaluation.__wrapped__(
#                 id_etudiant=1000,
#                 num_evaluation=eva.get_num_evaluation(),
#                 vue_associee="main_page",
#             )
#         assert response.status_code == 302


# def test_bareme_apercu_evaluation_introuvable(testapp):
#     with testapp.app_context():
#         etu = Etudiant.query.first()
#         with testapp.test_request_context():
#             response = bareme_apercu(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=1000,
#                 vue_associee="main_page",
#             )
#         assert response.status_code == 302


# def test_bareme_apercu_etudiant_introuvable(testapp):
#     with testapp.app_context():
#         _, eva = creer_evaluation_simple()
#         with testapp.test_request_context():
#             response = bareme_apercu(
#                 id_etudiant=1000,
#                 num_evaluation=eva.get_num_evaluation(),
#                 vue_associee="main_page",
#             )
#         assert response.status_code == 302


# # ────────────────────────────────────────────
# # Test évaluation complète avec groupe, critères, livrables, bonus, notes
# # ────────────────────────────────────────────

# def test_bareme_evaluation_avec_groupe_et_donnees(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_complete()

#         with testapp.test_request_context():
#             result = bareme_evaluation.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=eva.get_num_evaluation(),
#                 vue_associee="main_etudiant",
#             )
#         result_str = str(result)
#         assert "Eval test" in result_str
#         assert "Lisibilité" in result_str
#         assert "Compte rendu" in result_str
#         assert "Participation" in result_str
#         assert "Barème maximal (Points bruts)" in result_str


# def test_bareme_apercu_avec_groupe(testapp):
#     with testapp.app_context():
#         etu, eva = creer_evaluation_complete()

#         with testapp.test_request_context():
#             result = bareme_apercu(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=eva.get_num_evaluation(),
#                 vue_associee="main_etudiant",
#             )
#         result_str = str(result)
#         assert "Eval test" in result_str
#         assert "Lisibilité" in result_str
#         assert "Compte rendu" in result_str
#         assert "Participation" in result_str


# # ────────────────────────────────────────────
# # Test sans groupe mais avec critères/livrables/bonus (branche else l.40)
# # ────────────────────────────────────────────

# def test_bareme_evaluation_sans_groupe_avec_donnees(testapp):
#     with testapp.app_context():
#         etu = Etudiant.query.first()
#         res = Ressource("RTest", 2025, False, False, 1)
#         db.session.add(res)
#         db.session.commit()

#         eva = Evaluation(
#             nom_evaluation="Eval test",
#             description_evaluation="Desc",
#             date_creation=date(2026, 1, 1),
#             coef_evaluation=1.0,
#             git_demande=False,
#             id_ressource=res.get_id_ressource(),
#         )
#         db.session.add(eva)
#         db.session.commit()

#         comp = Competence.query.first()
#         acs = Apprentissage("A1", "Optimiser", comp.get_num_competence())
#         db.session.add(acs)
#         db.session.commit()

#         crit = Critere(1, "Qualité", 10.0, "individuel", "A1", eva.get_num_evaluation())
#         db.session.add(crit)

#         liv = Livrable(1, "Rapport", 15.0, eva.get_num_evaluation(), "individuel")
#         db.session.add(liv)

#         bon = Bonus(1, "Bonus indiv", 3.0, eva.get_num_evaluation(), "individuel")
#         db.session.add(bon)
#         db.session.commit()

#         # Notes individuelles sans groupe
#         oc = ObtenirCritere(etu.get_id_etudiant(), crit.get_id_critere(), 8.0, eva.get_num_evaluation())
#         db.session.add(oc)

#         ol = ObtenirLivrable(etu.get_id_etudiant(), liv.get_id_livrable(), 12.0)
#         db.session.add(ol)

#         ob = ObtenirBonus(etu.get_id_etudiant(), bon.get_id_bonus(), 2.0)
#         db.session.add(ob)
#         db.session.commit()

#         with testapp.test_request_context():
#             result = bareme_evaluation.__wrapped__(
#                 id_etudiant=etu.get_id_etudiant(),
#                 num_evaluation=eva.get_num_evaluation(),
#                 vue_associee="main_etudiant",
#             )
#         result_str = str(result)
#         assert "Qualité" in result_str
#         assert "Rapport" in result_str
#         assert "Bonus indiv" in result_str
