from .app import app
from EvalO.form import Auto_eval_form, Feedback_form

from flask import render_template, request


@app.route("/")
def hello_world():
    return render_template("base.html", title="Hello World")



@app.route("/auto-eval/")
def auto_eval():
    form = Auto_eval_form()
    return render_template("auto_eval.html", title="Auto Evaluation", form=form)



@app.route("/feedback/")
def feedback():
    form = Feedback_form()
    return render_template("feedback.html", title="Noter les elèves", form=form)

