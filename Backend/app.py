import os
from flask import Flask
from flask_migrate import Migrate
from models import db
from flask_restful import Api

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///medical-app.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
api = Api(app)
migrate = Migrate(app, db)
db.init_app(app)
