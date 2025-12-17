# from EvalO.app import db, login_manager
# from EvalO.model.etudiant import Etudiant
# from EvalO.model.enseignant import Enseignant

# @login_manager.user_loader
# def load_user(user_id):
#     type_user, id_ = user_id.split(":")

#     if type_user == "ETUDIANT":
#         return Etudiant.get_etudiant(id_)

#     if type_user == "ENSEIGNANT":
#         return Enseignant.get_one(id_)

#     return None