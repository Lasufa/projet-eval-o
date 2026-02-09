from flask import Flask
from flask_login import LoginManager

from flask_sqlalchemy import SQLAlchemy
from flask_bootstrap5 import Bootstrap
from flask_caching import Cache


app=Flask(__name__)
app.config.from_object('config')
app.secret_key = "00000000000000000000000000000000"
cache=Cache(app,config={'CACHE_TYPE':'simple'})
login_manager = LoginManager(app)
login_manager.login_view = "login_etudiant"
login_manager.login_message = None
db = SQLAlchemy(app)
session = db.session 
Bootstrap(app)

if __name__== "__main__" : # pragma: no cover
    app.run(debug=True)