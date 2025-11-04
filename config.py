import os
SECRET_KEY = "2lzUl{$*D6#`8uXqlU."

basedir = os.path.abspath(os.path.dirname(__file__))
SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'evalo.db')
SECRET_KEY = "2lzUl{$*D6#`8uXqlU."
# SQLALCHEMY_DATABASE_URI = "mysql+pymysql://alex_travail:alex_travail@localhost/evalo"
#SQLALCHEMY_DATABASE_URI = "mysql://monet:monet@servinfo-maria/DBmonet"

SQLALCHEMY_TRACK_MODIFICATIONS = False
