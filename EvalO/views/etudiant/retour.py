from EvalO.app import app

from flask import redirect, url_for

@app.route("/etudiant/<int:id_etudiant>/retour/<string:vue_associe>/")
def retour_vue_associe(id_etudiant, vue_associe):
    return redirect(url_for(vue_associe, id_etudiant=id_etudiant))