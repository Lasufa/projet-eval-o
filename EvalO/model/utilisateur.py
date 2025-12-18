from EvalO.model.etudiant import Etudiant
from EvalO.model.enseignant import Enseignant
from ..app import login_manager

# @login_manager.user_loader
# def load_user(user_id):
#     """
#     Charger un utilisateur à partir de la base de données via son ID.
#     Flask-Login fournit user_id sous forme de string.
#     """
#     try:
#         user_id = int(user_id)
#     except ValueError:
#         return None

#     user = Etudiant.query.get(user_id)
#     if user:
#         return user

#     return Enseignant.query.get(user_id)

# @login_manager.user_loader
# def load_user(username):
#     return Enseignant.query.get(username)