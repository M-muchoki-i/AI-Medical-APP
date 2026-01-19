from flask_restful import Resource
from models import AdviceTemplate, SafeMedicalAdvice

class SafeMedicalAdviceResource(Resource):
   
    def get(self, id):
        advice = SafeMedicalAdvice.query.get_or_404(id)
        return advice.to_dict(), 200
    def generate_advice(self, triage_decision):
        risk_level = triage_decision.risk_level
        if risk_level == "red":
            advice_text = (
                "Based on your symptoms, it is crucial to seek immediate medical attention. "
                "Please go to the nearest emergency room or call emergency services."
            )
        if risk_level== "yellow":
            advice_text = (
                "Your symptoms suggest that you should see a healthcare professional soon. "
                "Consider scheduling an appointment with your doctor for further evaluation."
            )
            # 
        if risk_level =="green":
            return  AdviceTemplate.query.filter_by(risk_level="green").first()

