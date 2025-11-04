from flask import Flask

from flask_sqlalchemy import SQLAlchemy
from flask_bootstrap5 import Bootstrap
from flask_login import LoginManager


app=Flask(__name__)
app.config.from_object('config')
#login_manager = LoginManager(app)
#login_manager.login_view = "login"
db = SQLAlchemy(app)
session = db.session 
Bootstrap(app)

if __name__== "__main__" :
    app.run(debug=True)