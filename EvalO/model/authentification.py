from functools import wraps
from EvalO.model.enseignant import Enseignant
from EvalO.model.etudiant import Etudiant
from flask_login import current_user
from flask import redirect, url_for, request

def etudiant_required(id_param="id_etudiant"):
    def decorator(f):
        @wraps(f)
        def login_etudiant(*args, **kwargs):
            if not current_user.is_authenticated:
                return redirect(url_for('login_etudiant'))
            if not isinstance(current_user, Etudiant):
                return redirect(url_for('login_etudiant'))
            route_id = kwargs.get(id_param)
            if route_id is not None and int(route_id) != int(current_user.get_id_etudiant()):
                new_view_args=request.view_args.copy()
                new_view_args[id_param]=current_user.get_id_etudiant()
                return redirect(url_for(request.endpoint, **new_view_args))
            return f(*args, **kwargs)
        return login_etudiant
    return decorator

def enseignant_required(id_param="id_enseignant"):
    def decorator(f):
        @wraps(f)
        def login_enseignant(*args, **kwargs):
            if not current_user.is_authenticated:
                return redirect(url_for('login_enseignant'))
            if not isinstance(current_user, Enseignant):
                return redirect(url_for('login_enseignant'))
            route_id = kwargs.get(id_param)
            if route_id is not None and int(route_id) != int(current_user.get_id_enseignant()):
                new_view_args = request.view_args.copy()
                new_view_args[id_param] = current_user.get_id_enseignant()
                return redirect(url_for(request.endpoint, **new_view_args))
            return f(*args, **kwargs)
        return login_enseignant
    return decorator