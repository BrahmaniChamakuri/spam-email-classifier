"""
predict.py
----------
Loads the saved model + vectorizer and classifies new email text as
"spam" or "ham" (not spam).

Usage:
    python predict.py "Congratulations! You have won a free iPhone, click here now!"

If you run it with no arguments, it will classify a few example emails
built into this script, and then let you type your own emails to test.
"""

import sys
import os
import joblib

MODEL_DIR = "model"


def load_model():
    model_path = os.path.join(MODEL_DIR, "spam_model.joblib")
    vectorizer_path = os.path.join(MODEL_DIR, "vectorizer.joblib")

    if not os.path.exists(model_path) or not os.path.exists(vectorizer_path):
        print("ERROR: Model files not found. Run 'python train.py' first.")
        sys.exit(1)

    model = joblib.load(model_path)
    vectorizer = joblib.load(vectorizer_path)
    return model, vectorizer


def classify(text, model, vectorizer):
    vec = vectorizer.transform([text])
    prediction = model.predict(vec)[0]
    return prediction


def main():
    model, vectorizer = load_model()

    # If the user passed an email as a command-line argument, classify it and exit.
    if len(sys.argv) > 1:
        email_text = " ".join(sys.argv[1:])
        result = classify(email_text, model, vectorizer)
        print(f"\nEmail: {email_text}")
        print(f"Prediction: {result.upper()}")
        return

    # Otherwise, run a small demo + interactive loop.
    demo_emails = [
        "Hi team, can we reschedule our meeting to Thursday afternoon?",
        "CONGRATULATIONS! You have won a free iPhone 16! Click here now to claim it!",
        "Attached is the report you asked for, let me know if changes are needed.",
        "URGENT: Your account will be suspended, verify your details immediately!",
    ]

    print("Demo predictions on example emails:\n")
    for email in demo_emails:
        result = classify(email, model, vectorizer)
        print(f"  [{result.upper():5}]  {email}")

    print("\nType an email below to classify it yourself (or press Enter to quit).")
    while True:
        user_input = input("\nEmail text: ").strip()
        if not user_input:
            print("Goodbye!")
            break
        result = classify(user_input, model, vectorizer)
        print(f"Prediction: {result.upper()}")


if __name__ == "__main__":
    main()
