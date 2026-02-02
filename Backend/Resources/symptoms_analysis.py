from flask_restful import Resource,reqparse

from models import db
from models import SymptomsAnalysis

class SymptomsAnalysisResource(Resource):
    SYMPTOM_MAP = {
    "headache": ["headache", "maumivu ya kichwa", "kichwa inauma"],
    "stomach_pain": ["stomach pain", "kuumwa tumbo"],
    "nausea": ["nausea", "kichefuchefu"],
    "cold": ["cold", "mafua"],
    "fever": ["fever", "homa"]
}
    CAUSES_MAP = {
    "headache": ["stress", "dehydration", "lack of sleep"],
    "nausea": ["food poisoning", "flu", "pregnancy"],
    "stomach_pain": ["indigestion", "gas", "infection"],
    "cold": ["viral infection", "weather change"]
}
    parser = reqparse.RequestParser()
    parser.add_argument('raw_input', type=str, required=True, help="Raw input text is required")
    parser.add_argument('symptoms', type=list, location='json')
    parser.add_argument('duration', type=str)
    parser.add_argument('severity', type=str)
    parser.add_argument('possible_causes', type=list, location='json')

    def get(self, id=None):
        if id is None:
            symptom_analysis = SymptomsAnalysis.query.all()
            return [item.to_dict() for item in symptom_analysis], 200
        else:
            symptom_analysis = SymptomsAnalysis.query.filter_by(id=id).first()
            if symptom_analysis:
                return symptom_analysis.to_dict(), 200
            return{"message": "Symptom analysis not found"}, 404
    
    def post(self):
        data = self.parser.parse_args()
        
        # Extract possible causes from raw input
        possible_causes = self.possible_causes(data['raw_input'])
        data['possible_causes'] = possible_causes
        
        symptoms_analysis_data = SymptomsAnalysis(**data)
        db.session.add(symptoms_analysis_data)
        db.session.commit()
        
        return symptoms_analysis_data.to_dict(), 201
    
    def extract_symptoms(self, text):
        text_lower = text.lower()
        detected_symptoms = []
        # iterate through the symptom map to find keywords in the text
        for symptom, keywords in self.SYMPTOM_MAP.items():
            # check if any keyword for this symptom is in the text
            for keyword in keywords:
                if keyword in text_lower:
                    # Add the symptom to the list if a keyword is found
                    detected_symptoms.append(symptom)
                    break
        return detected_symptoms
    
    def duration(self,text):
        if "today" in text or "leo" in text:
            return " less than a 1 day"
        if "yesterday " or "jana" in text:
            return "1 day"
        if "week" in text or "wiki" in text:
            return "7 days"
        return "unknown"
    
    def severity(self,text):
        if "mild" in text or "nyepesi" in text:
            return "mild"
        if "moderate" in text or "kati" in text:
            return "moderate"
        if "severe" in text or "kubwa" in text:
            return "severe"
        return "unknown"
    
    def possible_causes(self,text):
        # Extract symptoms first
        causes = set()
        symptoms = self.extract_symptoms(text)
        # For each symptom, get possible causes
        for symptom in symptoms:
            # Update causes set to avoid duplicates
            causes.update(self.CAUSES_MAP.get(symptom))
            
        return list(causes)




