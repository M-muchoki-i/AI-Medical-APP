from models import db, QuestionTemplate

def seed_questions():
    from app import app
    
    with app.app_context():
        questions = [
            QuestionTemplate(
                question_text="Do you have a fever?",
                question_type="yes_no",
                related_symptom="fever",
                priority=1,
                risk_level="yellow"
            ),
            QuestionTemplate(
                question_text="How severe is your pain on a scale of 1 to 10?",
                question_type="scale",
                related_symptom="pain_severity",
                priority=1,
                risk_level="yellow"
            ),
            QuestionTemplate(
                question_text="Do you have stiffness in your neck?",
                question_type="yes_no",
                related_symptom="stiff_neck",
                priority=1,
                risk_level="red"
            ),
            QuestionTemplate(
                question_text="Are you experiencing difficulty breathing?",
                question_type="yes_no",
                related_symptom="breathing_difficulty",
                priority=1,
                risk_level="red"
            ),
            QuestionTemplate(
                question_text="How long have you had these symptoms?",
                question_type="text",
                related_symptom="duration",
                priority=2
            ),
        ]

        db.session.add_all(questions)
        db.session.commit()

        print("✅ Question templates seeded successfully")
