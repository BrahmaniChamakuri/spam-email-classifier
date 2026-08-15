"""
train.py
--------
Loads data/emails.csv, converts the email text into numeric features using
TF-IDF, trains TWO models (Naive Bayes and SVM) so you can compare them,
prints accuracy metrics, and saves the better model + vectorizer to disk
so predict.py can reuse them later.
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import os

DATA_PATH = os.path.join("data", "emails.csv")
MODEL_DIR = "model"


def main():
    # 1. Load the dataset
    print("Loading dataset...")
    df = pd.read_csv(DATA_PATH)
    print(f"Loaded {len(df)} emails.")
    print(df["label"].value_counts(), "\n")

    X = df["text"]
    y = df["label"]

    # 2. Split into training (80%) and testing (20%) sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"Training on {len(X_train)} emails, testing on {len(X_test)} emails.\n")

    # 3. Convert text into TF-IDF numeric features
    #    TF-IDF gives each word a weight based on how important/rare it is.
    vectorizer = TfidfVectorizer(stop_words="english", max_features=3000)
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    # 4. Train a Naive Bayes classifier
    print("=" * 50)
    print("Training Naive Bayes classifier...")
    nb_model = MultinomialNB()
    nb_model.fit(X_train_vec, y_train)
    nb_preds = nb_model.predict(X_test_vec)
    nb_acc = accuracy_score(y_test, nb_preds)
    print(f"Naive Bayes accuracy: {nb_acc:.4f}")
    print(classification_report(y_test, nb_preds))

    # 5. Train an SVM classifier
    print("=" * 50)
    print("Training SVM (LinearSVC) classifier...")
    svm_model = LinearSVC()
    svm_model.fit(X_train_vec, y_train)
    svm_preds = svm_model.predict(X_test_vec)
    svm_acc = accuracy_score(y_test, svm_preds)
    print(f"SVM accuracy: {svm_acc:.4f}")
    print(classification_report(y_test, svm_preds))

    # 6. Pick whichever model scored higher and save it
    if svm_acc >= nb_acc:
        best_model, best_name, best_acc = svm_model, "SVM", svm_acc
    else:
        best_model, best_name, best_acc = nb_model, "Naive Bayes", nb_acc

    print("=" * 50)
    print(f"Best model: {best_name} (accuracy {best_acc:.4f})")
    print("Confusion matrix (rows=actual, cols=predicted, order=[ham, spam]):")
    preds = best_model.predict(X_test_vec)
    print(confusion_matrix(y_test, preds, labels=["ham", "spam"]))

    # 7. Save the model and vectorizer so predict.py can load them later
    os.makedirs(MODEL_DIR, exist_ok=True)
    joblib.dump(best_model, os.path.join(MODEL_DIR, "spam_model.joblib"))
    joblib.dump(vectorizer, os.path.join(MODEL_DIR, "vectorizer.joblib"))
    print(f"\nSaved model to {MODEL_DIR}/spam_model.joblib")
    print(f"Saved vectorizer to {MODEL_DIR}/vectorizer.joblib")


if __name__ == "__main__":
    main()
