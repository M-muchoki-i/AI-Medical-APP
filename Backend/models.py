# from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData
from sqlalchemy.orm import declarative_base
from sqlalchemy_serializer import SerializerMixin

naming_convention = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}

metadata = MetaData(naming_convention=naming_convention)

# contains definitions of tables and associated schema constructs
metadata = MetaData()

# create the Flask SQLAlchemy extension
db = SQLAlchemy(metadata=metadata)
# Create declarative base for model definitions
Base = declarative_base()


class SymptomsAnalysis(db.Model, SerializerMixin):
    __tablename__ = "symptoms_analysis"
    serialize_rules =("-triage_decision.symptoms_analysis","-follow_up_questions.symptoms_analysis","image_analysis_results.symptoms_analysis","-red_flag_events.symptoms_analysis",)
    id = db.Column(db.Integer, primary_key=True)
    raw_input = db.Column(db.Text, nullable=False)
    language = db.Column(db.String(10))
    symptoms = db.Column(db.JSON)
    duration = db.Column(db.String(50))
    severity = db.Column(db.String(20))
    possible_causes = db.Column(db.JSON)
    triage_decision = db.relationship(
        "TriageDecision", back_populates="symptoms_analysis", uselist=False
    )
    follow_up_questions = db.relationship(
        "FollowUpQuestion", back_populates="symptoms_analysis", lazy=True
    )
    image_analysis_results = db.relationship(
        "ImageAnalysisResult", back_populates="symptoms_analysis", lazy=True
    )
    red_flag_events = db.relationship(
        "RedFlagEvent", back_populates="symptoms_analysis", lazy=True
    )

    def __repr__(self):
        return f"<SymptomsAnalysis(id={self.id}, symptoms={self.symptoms}, diagnosis={self.diagnosis})>"


class TriageDecision(db.Model, SerializerMixin):
    __tablename__ = "triage_decisions"
    serialize_rules =("-symptoms_analysis.triage_decision","-safe_medical_advice.triage_decision","-explanation_messages.triage_decision",)

    id = db.Column(db.Integer, primary_key=True)

    # 🚦 Urgency level
    risk_level = db.Column(
        db.Enum("green", "yellow", "red", name="risk_level_enum"), nullable=False
    )

    # 🧠 Explanation (important for trust & audits)
    decision_reason = db.Column(db.Text, nullable=False)

    # ✅ Safe next step
    recommended_action = db.Column(db.Text, nullable=False)

    # 🚨 Which danger rules were triggered
    red_flags_triggered = db.Column(db.JSON)
    # 🔍 How confident the system is
    confidence_level = db.Column(db.String(20))

    # 🔗 Link to SymptomAnalysis (Model #1)
    symptom_analysis_id = db.Column(
        db.Integer, db.ForeignKey("symptoms_analysis.id"), nullable=False
    )
    symptoms_analysis = db.relationship(
        "SymptomsAnalysis", back_populates="triage_decision"
    )
    safe_medical_advice = db.relationship(
        "SafeMedicalAdvice", back_populates="triage_decision", uselist=False
    )
    explanation_messages = db.relationship(
        "ExplanationMessage", back_populates="triage_decision", uselist=False
    )
   

    def __repr__(self):
        return f"<TriageDecision(id={self.id}, risk_level={self.risk_level}, recommended_action={self.recommended_action})>"


class FollowUpQuestion(db.Model, SerializerMixin):
    __tablename__ = "follow_up_questions"
    serialize_rules =("-symptoms_analysis.follow_up_questions",)

    id = db.Column(db.Integer, primary_key=True)

    # 🔗 Optional: linked triage decision
    triage_decision_id = db.Column(
        db.Integer, db.ForeignKey("triage_decisions.id"), nullable=True
    )

    # ❓ The actual question
    question_text = db.Column(db.Text, nullable=False)

    # 🧩 Question format
    question_type = db.Column(db.String(20))  # yes_no, scale, choice, text

    # 🎯 What symptom this question clarifies
    related_symptom = db.Column(db.String(50))

    # ⚠️ Importance (1 = must ask)
    priority = db.Column(db.Integer, default=3)

    # ✅ Has the user responded?
    answered = db.Column(db.Boolean, default=False)

    # 🗣 User response
    user_answer = db.Column(db.Text)
    # 🔗 Original symptom analysis
    symptoms_analysis_id = db.Column(
        db.Integer, db.ForeignKey("symptoms_analysis.id"), nullable=False
    )
    symptoms_analysis = db.relationship(
        "SymptomsAnalysis", back_populates="follow_up_questions"
    )
    
class QuestionTemplate(db.Model, SerializerMixin):
    __tablename__ = "question_templates"

    id = db.Column(db.Integer, primary_key=True)

    # ❓ The actual question
    question_text = db.Column(db.Text, nullable=False)

    # 🧩 Question format
    question_type = db.Column(db.String(20))  # yes_no, scale, choice, text

    # 🎯 What symptom this question clarifies
    related_symptom = db.Column(db.String(50))
   
    # ⚠️ Importance (1 = must ask)
    priority = db.Column(db.Integer, default=3)
    risk_level = db.Column(db.Enum("green", "yellow", "red", name="risk_level_enum"))

class AdviceTemplate(db.Model, SerializerMixin):
    __tablename__ = "advice_templates"

    id = db.Column(db.Integer, primary_key=True)

    condition = db.Column(db.String(50), nullable=False)
    risk_level = db.Column(
        db.Enum("green", "yellow", "red", name="risk_level_enum"), nullable=False
    )
    advice_text = db.Column(db.Text, nullable=False)
    warning_text = db.Column(db.Text, nullable=False)
    when_to_seek_help = db.Column(db.Text, nullable=False)



class SafeMedicalAdvice(db.Model, SerializerMixin):
    __tablename__ = "safe_medical_advice"
    serialize_rules =("-triage_decision.safe_medical_advice",)

    id = db.Column(db.Integer, primary_key=True)

    # 🧠 Broad category, NOT diagnosis
    condition_category = db.Column(
        db.String(50)
    )  # e.g. headache, stomach discomfort, cold

    # 🏠 Safe home care actions
    home_care_steps = db.Column(db.JSON)

    # 💊 OTC categories only (no dosing)
    otc_categories = db.Column(db.JSON)

    # ⚠️ Important safety warnings
    warnings = db.Column(db.JSON)

    # 🚨 When to stop self-care
    stop_self_care_if = db.Column(db.JSON)

    # 📜 Legal & ethical protection
    disclaimer = db.Column(db.Text)
    # 🔗 Link to triage outcome
    triage_decision_id = db.Column(
        db.Integer, db.ForeignKey("triage_decisions.id"), nullable=False
    )
    triage_decision = db.relationship(
        "TriageDecision", back_populates="safe_medical_advice"
    )


class ImageAnalysisResult(db.Model, SerializerMixin):
    __tablename__ = "image_analysis_results"
    serialize_rules =("-symptoms_analysis.image_analysis_results",)

    id = db.Column(db.Integer, primary_key=True)

    # 🖼️ Image storage reference
    image_path = db.Column(db.String(255), nullable=False)

    # 👁️ Visual observations (non-diagnostic)
    detected_patterns = db.Column(db.JSON)

    # 🧠 Broad categories, NOT diagnosis
    possible_conditions = db.Column(db.JSON)

    # 📊 Model certainty
    confidence_level = db.Column(db.String(20))  # low / medium / high

    # ⚠️ Mandatory safety message
    safety_warning = db.Column(db.Text, nullable=False)

    # 🚨 Escalation indicator
    requires_human_review = db.Column(db.Boolean, default=False)
    # 🔗 Link to original symptom input
    symptom_analysis_id = db.Column(
        db.Integer, db.ForeignKey("symptoms_analysis.id"), nullable=False
    )
    symptoms_analysis = db.relationship(
        "SymptomsAnalysis", back_populates="image_analysis_results"
    )

    # created_at = db.Column(db.DateTime, default=datetime.utcnow)


class RedFlagEvent(db.Model, SerializerMixin):
    __tablename__ = "red_flag_events"
    serialize_rules =("-symptoms_analysis.red_flag_events",)

    id = db.Column(db.Integer, primary_key=True)

    # 🔗 Optional image context
    image_analysis_id = db.Column(
        db.Integer, db.ForeignKey("image_analysis_results.id"), nullable=True
    )

    # 🚨 Triggered danger signals
    detected_flags = db.Column(db.JSON, nullable=False)

    # ⚠️ Level of escalation
    escalation_level = db.Column(
        db.Enum("urgent", "emergency", name="escalation_level_enum"), nullable=False
    )

    # 📣 Clear, direct instruction
    escalation_message = db.Column(db.Text, nullable=False)

    # 🔒 Blocks all other advice
    advice_blocked = db.Column(db.Boolean, default=True)

    # 📊 Certainty of detection
    confidence_level = db.Column(db.String(20))
    # 🔗 Core symptom input
    symptom_analysis_id = db.Column(
        db.Integer, db.ForeignKey("symptoms_analysis.id"), nullable=False
    )
    symptoms_analysis = db.relationship(
        "SymptomsAnalysis", back_populates="red_flag_events"
    )

    # created_at = db.Column(db.DateTime, default=datetime.utcnow)


class LocalizationMapping(db.Model):
    __tablename__ = "localization_mappings"

    id = db.Column(db.Integer, primary_key=True)

    # 🗣 What the user says
    input_term = db.Column(db.String(100), nullable=False)

    # 🧠 Standardized meaning
    normalized_term = db.Column(db.String(100), nullable=False)

    # 🌍 Language variant
    language = db.Column(db.String(5))  # sw, sh, en

    # 🧩 What type of info this is
    category = db.Column(db.String(30))  # symptom, severity, duration

    # 📝 Extra cultural context
    notes = db.Column(db.Text)

    # created_at = db.Column(db.DateTime, default=datetime.utcnow)


class ExplanationMessage(db.Model, SerializerMixin):
    __tablename__ = "explanation_messages"
    serialize_rules =("-triage_decision.explanation_messages",)

    id = db.Column(db.Integer, primary_key=True)

    # 🔗 Optional safety override
    red_flag_event_id = db.Column(
        db.Integer, db.ForeignKey("red_flag_events.id"), nullable=True
    )

    # 🗣 Human-readable explanation
    explanation_text = db.Column(db.Text, nullable=False)

    # 🎙 Tone control for UI
    tone = db.Column(db.String(20))  # calm, urgent, reassuring

    # ⚠️ Honest uncertainty
    uncertainty_note = db.Column(db.Text)

    # 🤍 Ethical reassurance
    trust_statement = db.Column(db.Text)
    # 🔗 Main decision being explained
    triage_decision_id = db.Column(
        db.Integer, db.ForeignKey("triage_decisions.id"), nullable=False
    )
    triage_decision = db.relationship(
        "TriageDecision", back_populates="explanation_messages"
    )

    # created_at = db.Column(db.DateTime, default=datetime.utcnow)
