from flask_restful import Resource
from models import FollowUpQuestion
from seed_questions import QuestionTemplate

class FollowUpQuestionResource(Resource):
    def get(self, id):
        follow_up_question = FollowUpQuestion.query.get_or_404(id)
        return follow_up_question.to_dict(), 200

    def get_follow_up_questions(self, symptoms):
        # Query the database for active question templates related to the provided symptoms
        # Filter by: symptoms matching the input list and is_active flag set to True
        # Sort results by priority to show most important questions first
        return QuestionTemplate.query.filter(
            QuestionTemplate.related_symptom.in_(symptoms),
            QuestionTemplate.is_active
        ).order_by(QuestionTemplate.priority).all()

