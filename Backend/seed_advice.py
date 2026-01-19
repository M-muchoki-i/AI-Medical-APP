from app import app
from models import AdviceTemplate
from models import db

with app.app_context():
 
    advice_templates = [

        # 🟢 Stomach Ache
        AdviceTemplate(
            condition="stomach_ache",
            risk_level="green",
            advice_text="""
Rest and avoid strenuous activity.
Sip clean water or oral rehydration fluids.
Eat light foods such as bananas, rice, or toast.
A warm compress on the abdomen may help relieve discomfort.
""",
            warning_text="""
Avoid spicy, oily, or heavy foods.
Do not self-medicate with antibiotics.
Avoid pain relievers on an empty stomach.
""",
            when_to_seek_help="""
Seek medical care if the pain becomes severe,
vomiting or diarrhea lasts more than 24 hours,
there is blood in stool or vomit,
or pain is localized to one side.
"""
        ),

        # 🟢 Headache
        AdviceTemplate(
            condition="headache",
            risk_level="green",
            advice_text="""
Rest in a quiet, dark room.
Drink enough water.
Gently stretch your neck and shoulders.
A cold or warm compress may help.
""",
            warning_text="""
Avoid excessive screen time.
Do not overuse pain relievers.
Do not ignore sudden or severe headaches.
""",
            when_to_seek_help="""
Seek medical care if the headache is sudden and severe,
there is fever with a stiff neck,
vision or speech changes occur,
or the headache follows a head injury.
"""
        ),

        # 🟢 Fever (Low-grade)
        AdviceTemplate(
            condition="fever",
            risk_level="green",
            advice_text="""
Rest and avoid heavy activity.
Drink plenty of fluids.
Wear light clothing.
Monitor your temperature regularly.
""",
            warning_text="""
Do not over-bundle with heavy blankets.
Avoid alcohol.
Do not give aspirin to children.
""",
            when_to_seek_help="""
Seek medical care if fever lasts more than two days,
the fever is very high,
confusion or breathing difficulty occurs,
or fever occurs in young children or during pregnancy.
"""
        ),

        # 🟢 Vomiting
        AdviceTemplate(
            condition="vomiting",
            risk_level="green",
            advice_text="""
Take small sips of water or oral rehydration solution.
Rest and avoid solid foods for a few hours.
Resume light meals slowly when vomiting stops.
""",
            warning_text="""
Avoid forcing food.
Avoid sugary drinks.
Watch for signs of dehydration.
""",
            when_to_seek_help="""
Seek medical care if vomiting lasts more than 24 hours,
there is blood in vomit,
severe abdominal pain develops,
or signs of dehydration appear.
"""
        ),

        # 🟢 General Body Aches / Cold
        AdviceTemplate(
            condition="cold_or_body_aches",
            risk_level="green",
            advice_text="""
Get adequate rest.
Stay well hydrated.
Use warm fluids for comfort.
Keep warm but comfortable.
""",
            warning_text="""
Avoid smoking.
Avoid crowded places when unwell.
Do not use antibiotics for colds.
""",
            when_to_seek_help="""
Seek medical care if symptoms worsen,
breathing becomes difficult,
fever persists,
or chest pain occurs.
"""
        ),
    ]

    db.session.add_all(advice_templates)
    db.session.commit()

    print("✅ Home care advice templates seeded successfully.")
