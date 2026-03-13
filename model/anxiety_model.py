from transformers import pipeline

classifier = pipeline("sentiment-analysis")

def detect_anxiety(text):

    result = classifier(text)[0]

    if result["label"] == "NEGATIVE" and result["score"] > 0.75:
        return "High Anxiety"

    elif result["label"] == "NEGATIVE":
        return "Moderate Anxiety"

    else:
        return "Low Anxiety"


def generate_advice(level):

    if level == "High Anxiety":
        return """
Take a deep breath and slow down.
Break your syllabus into small manageable parts.
Practice past papers and take short breaks while studying.
Try meditation or light exercise to calm your mind.
"""

    if level == "Moderate Anxiety":
        return """
Create a clear study schedule.
Avoid last-minute cramming.
Take short breaks and revise important concepts regularly.
Stay hydrated and get proper sleep.
"""

    return """
You seem confident and calm.
Continue revising regularly and maintain a healthy routine.
Stay positive and believe in your preparation.
"""