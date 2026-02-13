# from EvalO.app import db
# from EvalO.model.competence import Competence
# from EvalO.model.ressource import Ressource
# from EvalO.model.posseder import Posseder

# def test_competence_init(testapp):
#     with testapp.app_context():
#         c = Competence("Réaliser")
#         assert c.get_nom_competence() == "Réaliser"

# def test_competence_repr(testapp):
#     with testapp.app_context():
#         c = Competence("Optimiser")
#         c.set_num_competence(5)
#         assert repr(c) == "<Compétence (5) Optimiser>"

# def test_get_num_competence(testapp):
#     with testapp.app_context():
#         c = Competence("Traiter")
#         c.set_num_competence(7)
#         assert c.get_num_competence() == 7

# def test_get_ressources(testapp):
#     with testapp.app_context():
#         # Nettoyer tables
#         db.session.query(Posseder).delete()
#         db.session.query(Ressource).delete()
#         db.session.query(Competence).delete()
#         db.session.commit()

#         # Création d'une compétence
#         c = Competence("TestRessources")
#         c.add()
#         db.session.commit()

#         # Création d'une ressource
#         res = Ressource(
#             nom_ressource="R1",
#             promo_cible=2,
#             est_sae=False,
#             est_en_groupe=False,
#             semsestre_ressource=1
#         )
#         res.add()
#         db.session.commit()

#         # Création de la relation Posseder
#         poss = Posseder(
#             id_ressource=res.id_ressource,
#             num_competence=c.num_competence,
#             coeff_ressource=1.0
#         )
#         poss.add()
#         db.session.commit()

#         ressources = c.get_ressources()
#         assert len(ressources) == 1
#         assert ressources[0].get_nom_ressource() == "R1"

# def test_competence_db(testapp):
#     with testapp.app_context():
#         # Nettoyer la table pour éviter conflits
#         db.session.query(Competence).delete()
#         db.session.commit()

#         c = Competence("DB Test Competence")
#         c.add()
#         db.session.commit()

#         found = db.session.query(Competence).filter_by(nom_competence="DB Test Competence").first()
#         assert found is not None
#         assert found.get_nom_competence() == "DB Test Competence"
