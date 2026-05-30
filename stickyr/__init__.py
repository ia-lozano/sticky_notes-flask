from flask import Flask, render_template
#DO pip install -U Flask-SQLAlchemy
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase

#Creatin DB object (according to flask sqlAlchemy docs)
class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)

#Instantiating app
def create_app():
    app = Flask(__name__)
    #Config
    app.config.from_mapping(
        DEBUG = True,
        SECRET_KEY = 'dev',
        #'sqlite:///[db_name].db' 
        SQLALCHEMY_DATABASE_URI = 'sqlite:///notes.db'         
    )
    db.init_app(app)

    #Migrating models
    from . import models

    @app.route('/')
    def index():
        return render_template('index.html')
    
    from . import sticky
    app.register_blueprint(sticky.bp)

    #Creating SQL tables
    with app.app_context():
        db.create_all()

    #Do not forget to return app, otherwise all of this returns None...
    return app