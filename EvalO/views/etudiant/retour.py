from EvalO.app import app

from flask import redirect, url_for

@app.route("/etudiant/<int:id_etudiant>/retour/<string:vue_associee>", methods=["GET"])
def retour_vue_associee(id_etudiant, vue_associee):
    return redirect(url_for(vue_associee, id_etudiant=id_etudiant))