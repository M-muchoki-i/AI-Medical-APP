from flask_restful import Resource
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

    def get(self, id):
        analysis = SymptomsAnalysis.query.get_or_404(id)
        return analysis.to_dict(), 200
    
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
            causes.update(self.CAUSES_MAP.get(symptom, []))
            
        return list(causes)

        


  