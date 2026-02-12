import os
SECRET_KEY = "2lzUl{$*D6#`8uXqlU."

basedir = os.path.abspath(os.path.dirname(__file__))
#SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'evalo.db') # ancienne bd
# SQLALCHEMY_DATABASE_URI = "mysql+pymysql://alex_travail:alex_travail@localhost/evalo"
<<<<<<< HEAD
# SQLALCHEMY_DATABASE_URI = "mysql://monet:monet@servinfo-maria/DBmonet"
SQLALCHEMY_DATABASE_URI = "mysql+pymysql://sileye_travail:blip2006@localhost/evalo"
=======
SQLALCHEMY_DATABASE_URI = "mysql://monet:monet@servinfo-maria/DBmonet"
# SQLALCHEMY_DATABASE_URI = "mysql+pymysql://sileye_travail:blip2006@localhost/evalo"
>>>>>>> note-dynamique
# SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:4dameorc@localhost:3306/DBmonet"
# SQLALCHEMY_DATABASE_URI = "mysql+pymysql://godzik:godzik@servinfo-maria/DBgodzik"

SQLALCHEMY_TRACK_MODIFICATIONS = False
