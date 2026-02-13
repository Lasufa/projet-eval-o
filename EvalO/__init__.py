from EvalO.model import *
from .app import app, login_manager

from EvalO.views import *

from EvalO import views
import EvalO.commands

from EvalO.model.enseignant import Enseignant
from EvalO.model.etudiant import Etudiant

@login_manager.user_loader
def load_user(user_id):
    """
        Cette fonction est utilisée par Flask-Login

    Args:
        user_id (int): L'identifiant de l'utilisateur

    Returns:
        None: Si l'utilisateur n'est pas trouvé
    """
    try:
        user_type, real_id = user_id.split(":")
        real_id = int(real_id)
    except ValueError:
        return None

    if user_type == "enseignant":
        return Enseignant.query.get(real_id)

    if user_type == "etudiant":
        return Etudiant.query.get(real_id)

    return None
