import os
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-key-for-production")

QUESTIONS = [
    {
        "question": "Which language is primarily used with Flask?",
        "options": ["Java", "Python", "C", "Ruby"],
        "answer": 1,
        "explanation": "Flask is a lightweight web framework written in Python."
    },
    {
        "question": "What does HTML stand for?",
        "options": ["HyperText Markup Language", "HighText Machine Language",
                    "Hyper Transfer Main Link", "Home Tool Markup Language"],
        "answer": 0,
        "explanation": "HTML stands for HyperText Markup Language."
    },
    {
        "question": "Which HTTP method is commonly used to submit form data?",
        "options": ["GET", "POST", "TRACE", "HEAD"],
        "answer": 1,
        "explanation": "POST sends form data in the request body."
    },
    {
        "question": "Which of these is a cloud platform?",
        "options": ["Google Cloud", "Notepad", "Calculator", "Paint"],
        "answer": 0,
        "explanation": "Google Cloud provides cloud computing services."
    },
    {
        "question": "Which file commonly lists Python package dependencies?",
        "options": ["index.html", "app.yaml", "requirements.txt", "README.png"],
        "answer": 2,
        "explanation": "requirements.txt lists packages that pip should install."
    }
]

@app.route("/", methods=["GET"])
def home():
    # Send only question text and options to the browser, never the answer key.
    public_questions = [
        {"question": q["question"], "options": q["options"]} for q in QUESTIONS
    ]
    return render_template("index.html", questions=public_questions)

@app.route("/submit", methods=["POST"])
def submit():
    score = 0
    results = []
    for i, q in enumerate(QUESTIONS):
        selected = request.form.get(f"q{i}")
        try:
            selected_index = int(selected) if selected is not None else None
        except ValueError:
            selected_index = None

        correct = selected_index == q["answer"]
        if correct:
            score += 1

        results.append({
            "question": q["question"],
            "options": q["options"],
            "selected": selected_index,
            "correct_answer": q["answer"],
            "is_correct": correct,
            "explanation": q["explanation"]
        })

    total = len(QUESTIONS)
    percentage = round((score / total) * 100)
    if percentage == 100:
        feedback = "Excellent! You answered every question correctly."
    elif percentage >= 60:
        feedback = "Good work! You have a good understanding. Keep practising."
    elif percentage >= 40:
        feedback = "Fair attempt. Revise the topics and try again."
    else:
        feedback = "Keep learning. Review the explanations and try again."

    return render_template(
        "result.html", results=results, score=score,
        total=total, percentage=percentage, feedback=feedback
    )

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    # Local development only. App Engine uses the configured Gunicorn entrypoint.
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)), debug=True)
