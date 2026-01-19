from flask_restful import Resource
from models import TriageDecision

class TriageDecisionResource(Resource):
    RISK_LEVEL_MAP = {"green":["home-care","mild-headache","runny-nose","sneezing","mild-cough","fatigue","indigestion","stress"] ,
                       "yellow": ["urgent","fever","swelling","vomiting","dehydration","diarrhea","ear pain","rash spreading"], 
                      "red": ["emergency","chest-pain","difficulty-breathing","severe-headache","unconsciousness","severe-bleeding","seizures","pregnancy","kids under 2"]}
    def get(self, id):
        triage = TriageDecision.query.get_or_404(id)
        return triage.to_dict(), 200
    
    def assess_risk_level(self,symptoms):
        symptoms_set = set(symptoms)
        # loops through the map dictionary to find matching symptoms
        for level, keywords in self.RISK_LEVEL_MAP.items():
            # converts keywords to a set for intersection between symptoms and keywords in risk level map
            if symptoms_set.intersection(set(keywords)):
                return level
        return {"risk_level": None,"message": "Insufficient information to provide guidance"}
    
    # def decision_reasoning(self,risk_level):
    #     pass 

    
        
    def recommended_action(self,risk_level):
        if risk_level =="red":
            # return" Immediate medical attention is required.See A doctor or Physician now."
             return {
            "explanation_text": (
                "Some of the symptoms you mentioned can be serious. "
                "For your safety, it’s important to seek medical care immediately."
            ),
            "tone": "urgent",
            "uncertainty_note": (
                "This guidance is based on the information shared and may not capture everything."
            ),
            "trust_statement": (
                "Seeking in-person care ensures you get the right help."
            )
        }
        if risk_level =="yellow":
            return {"explanation_text":("Some of your symptoms may need prompt attention. "),"tone":"urgent",
                    "uncertainty_note":("This guidance is based on the information shared and may not capture everything."),
                    "trust_statement":("Consider seeing a healthcare professional soon to ensure proper care.")}
        
        if risk_level =="green":
            return {"explanation_text":("Your symptoms seem mild and manageable at home. you can start with simple home care "),"tone":"home-care",
                    "uncertainty_note":("This guidance is based on the information shared and may not capture everything."),
                    "trust_statement":("If symptoms worsen or new symptoms appear, seek medical advice.")}
        
        return {"risk_level": None,"message": "Insufficient information to provide guidance"}