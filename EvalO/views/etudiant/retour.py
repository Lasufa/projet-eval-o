from EvalO.app import app

from flask import redirect, url_for

@app.route("/etudiant/<int:id_etudiant>/retour/<string:vue_associee>")
def retour_vue_associee(id_etudiant, vue_associee) -> str:
    """
        Redirige vers la vue associée à l'étudiant après une action.

    Args:
        id_etudiant (int): L'identifiant de l'étudiant.
        vue_associee (str): Le nom de la vue vers laquelle rediriger.

    Returns:
        str: La redirection vers la vue associée à l'étudiant.
    """
    return redirect(url_for(vue_associee, id_etudiant=id_etudiant))