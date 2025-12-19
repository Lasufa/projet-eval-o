from functools import wraps
from EvalO.model.enseignant import Enseignant
from EvalO.model.etudiant import Etudiant
from flask_login import current_user
from flask import redirect, url_for

def etudiant_required(f):
    @wraps(f)
    def login_etudiant(*args, **kwargs):
        if not current_user.is_authenticated :
            return redirect(url_for('login_etudiant'))
        if not isinstance(current_user, Etudiant):
            return redirect(url_for('login_etudiant'))
        return f(*args, **kwargs)
    return login_etudiant

def enseignant_required(f):
    @wraps(f)
    def login_enseignant(*args, **kwargs):
        if not current_user.is_authenticated:
            return redirect(url_for('login_enseignant'))
        if not isinstance(current_user, Enseignant):
            return redirect(url_for('login_enseignant'))
        return f(*args, **kwargs)
    return login_enseignant