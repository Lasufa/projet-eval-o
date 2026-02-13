# from datetime import date

# from EvalO.app import db
# from EvalO.model import Ressource, Evaluation, Competence, Etudiant, Groupe
# from EvalO.model.critere import Critere
# from EvalO.model.apprentissage import Apprentissage
# from EvalO.model.obtenir_critere import ObtenirCritere
# from EvalO.model.obtenir_critere_groupe import ObtenirCritereGroupe

# def test_critere_init_and_repr(testapp):
#     with testapp.app_context():
#         c = Critere(1, "Lisibilité", 10.0, "groupe", "A1", 1)
#         assert c.get_nom_critere() == "Lisibilité"
#         assert c.get_bareme_critere() == 10.0
#         assert not c.get_mode_evaluation()=="mixte"
#         assert c.get_num_apprentissage() == "A1"
#         assert c.get_num_evaluation() == 1
#         assert repr(c).startswith("<Critere (")

# def test_critere_getters(testapp):
#     with testapp.app_context():
#         competence=Competence("Optimiser")
#         competence.add()
#         db.session.commit()
#         apprentissage=Apprentissage("A2", "Optimiser le modèle", competence.get_num_competence())
#         apprentissage.add()
#         db.session.commit()
#         ressource = Ressource(
#             nom_ressource="R1",
#             promo_cible=2025,
#             est_sae=False,
#             est_en_groupe=False,
#             semsestre_ressource=1
#         )
#         ressource.add()
#         db.session.commit()

#         evalo = Evaluation(
#             nom_evaluation="Eval 1",
#             description_evaluation="Desc 1",
#             date_creation=date(2025, 12, 17),
#             coef_evaluation=1.0,
#             git_demande=False,
#             id_ressource=ressource.get_id_ressource()
#         )
#         evalo2 = Evaluation(
#             nom_evaluation="Eval 2",
#             description_evaluation="Desc 1",
#             date_creation=date(2025, 12, 17),
#             coef_evaluation=1.0,
#             git_demande=False,
#             id_ressource=ressource.get_id_ressource()
#         )
#         Evaluation.add_all([evalo, evalo2])
#         db.session.add(evalo)
#         db.session.commit()
#         c = Critere(1, "Structure", 5.0, "groupe", "A2", evalo2.get_num_evaluation())
#         c.add()
#         db.session.commit()

#         # Vérifie get_id_critere et get_num_apprentissage
#         assert c.get_num_apprentissage() == "A2"

#         # Vérifie les relations (devraient être vides à la création)
#         assert c.get_relation_obtenir_critere_etudiant() == []
#         assert c.get_relation_obtenir_critere_groupe() == []

# def test_critere_with_obtention_relations(testapp):
#     with testapp.app_context():
#         competence = Competence("Optimiser")
#         competence.add()
#         db.session.commit()
#         apprentissage = Apprentissage("A3", "Optimiser le modèle", competence.get_num_competence())
#         apprentissage.add()
#         db.session.commit()
#         ressource = Ressource(
#             nom_ressource="R1",
#             promo_cible=2025,
#             est_sae=False,
#             est_en_groupe=False,
#             semsestre_ressource=1
#         )
#         ressource.add()
#         db.session.commit()

#         evalo = Evaluation(
#             nom_evaluation="Eval 1",
#             description_evaluation="Desc 1",
#             date_creation=date(2025, 12, 17),
#             coef_evaluation=1.0,
#             git_demande=False,
#             id_ressource=ressource.get_id_ressource()
#         )
#         evalo.add()
#         db.session.commit()

#         c = Critere(1, "Fonctionnalité", 8.0, "mixte", "A3", evalo.get_num_evaluation())
#         c.add()
#         db.session.commit()

#         etudiant=Etudiant("Kinder", "Pingui", 2, "1234")
#         groupe=Groupe("Groupe BG", 4, evalo.get_num_evaluation())
#         etudiant.add()
#         groupe.add()
#         db.session.commit()
#         print(etudiant.get_id_etudiant())
#         # Création d'une relation ObtenirCritere
#         obt = ObtenirCritere(2, c.get_id_critere(), 7, evalo.get_num_evaluation())
#         obt.add()

#         # Création d'une relation ObtenirCritereGroupe
#         obtg = ObtenirCritereGroupe(1, c.get_id_critere(), 8, evalo.get_num_evaluation())
#         obtg.add()
#         db.session.commit()

#         # Vérifie que les getters renvoient bien les relations
#         assert obt in c.get_relation_obtenir_critere_etudiant()
#         assert obtg in c.get_relation_obtenir_critere_groupe()
