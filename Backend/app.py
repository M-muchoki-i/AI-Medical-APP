import os
from flask import Flask
from flask_migrate import Migrate
from models import db
from flask_restful import Api

from Resources.follow_up_questions import FollowUpQuestionResource
from Resources.triage_decision import TriageDecisionResource
from Resources.symptoms_analysis import SymptomsAnalysisResource
# from Resources.image_analysis_result import ImageAnalysisResource
from Resources.safe_medical_advice import SafeMedicalAdviceResource


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///medical-app.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
api = Api(app)
migrate = Migrate(app, db)
db.init_app(app)




api.add_resource(SafeMedicalAdviceResource, "/safe_medical_advice", "/safe_medical_advice/<int:id>")
api.add_resource(FollowUpQuestionResource, "/follow_up_questions", "/follow_up_questions/<int:id>")
api.add_resource(TriageDecisionResource, "/triage_decisions", "/triage_decisions/<int:id>")
api.add_resource(SymptomsAnalysisResource, "/symptoms_analysis", "/symptoms_analysis/<int:id>")
# api.add_resource(ImageAnalysisResource, "/image_analysis", "/image_analysis/<int:id>")