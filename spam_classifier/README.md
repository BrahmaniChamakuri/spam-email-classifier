# Spam Email Classifier — Complete Step-by-Step Guide

This project trains a machine learning model to tell "spam" emails apart
from "ham" (normal) emails, using two algorithms: **Naive Bayes** and
**SVM (Support Vector Machine)**. It picks whichever one performs better
and saves it so you can classify new emails afterward.

Every step below assumes you are starting from scratch on **Windows**.

---

## Folder contents

```
spam_classifier/
├── generate_dataset.py   # creates the training data (data/emails.csv)
├── train.py               # trains Naive Bayes + SVM, saves the best model
├── predict.py              # classifies new emails using the saved model
├── requirements.txt         # list of Python packages needed
└── README.md                 # this file
```

---

## Step 1: Check that Python is installed

1. Press the **Windows key**, type `cmd`, and press **Enter** to open
   Command Prompt.
2. In the black window that opens, type:
   ```
   python --version
   ```
   and press **Enter**.
3. If you see something like `Python 3.11.4`, you're good — skip to
   Step 2.
4. If you see an error like `'python' is not recognized`, you need to
   install Python first:
   - Go to https://www.python.org/downloads/
   - Click the yellow **"Download Python"** button.
   - Run the installer. **IMPORTANT:** on the first install screen,
     check the box at the bottom that says **"Add python.exe to PATH"**
     before clicking Install.
   - Once installed, close and reopen Command Prompt, then repeat
     step 2 to confirm it works.

## Step 2: Put the project folder somewhere you can find it

1. Open **File Explorer**.
2. Create (or choose) a parent folder for your projects, for example
   `C:\Users\<you>\Projects\`.
3. Copy the entire `spam_classifier` folder (with all the files listed
   above) into that Projects folder.
4. You should now have a path like:
   `C:\Users\<you>\Projects\spam_classifier\`

## Step 3: Open the project in VS Code (recommended)

1. Open **VS Code**.
2. Click **File → Open Folder...**
3. Select the `spam_classifier` folder (open this folder itself, not a
   subfolder inside it).
4. In VS Code, open a terminal inside the project: click
   **Terminal → New Terminal** from the top menu. A terminal panel
   will appear at the bottom, already pointed at your project folder.

   (If you'd rather not use VS Code, you can instead open Command
   Prompt and manually navigate there — see Step 4's alternative.)

## Step 4: Navigate to the project folder in the terminal

If you're using the VS Code terminal from Step 3, you're already in
the right folder — skip to Step 5.

If you're using plain Command Prompt instead:
1. Open Command Prompt (Windows key → type `cmd` → Enter).
2. Type `cd ` (with a trailing space) then paste your folder path, e.g.:
   ```
   cd C:\Users\<you>\Projects\spam_classifier
   ```
3. Press **Enter**. Your prompt should now show that folder path.

## Step 5: Create a virtual environment (keeps packages isolated)

This step is optional but strongly recommended so this project's
packages don't clash with other Python projects on your machine.

1. In the terminal (inside the `spam_classifier` folder), type:
   ```
   python -m venv venv
   ```
   and press Enter. This creates a `venv` folder inside your project.
2. Activate it by typing:
   ```
   venv\Scripts\activate
   ```
   and press Enter. You should now see `(venv)` at the start of your
   terminal line — that means it's active.
   - If Windows blocks this with a script-execution error, open
     PowerShell **as Administrator** (right-click PowerShell → "Run as
     Administrator") and run:
     ```
     Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
     ```
     type `Y` and Enter, then try activating again.

(Every time you come back to work on this project later, you'll need
to reactivate it with `venv\Scripts\activate` before running any
scripts.)

## Step 6: Install the required packages

1. With `(venv)` showing in your terminal, type:
   ```
   pip install -r requirements.txt
   ```
   and press Enter.
2. Wait for it to finish — it will download and install `pandas`,
   `scikit-learn`, and `joblib`. This can take a minute or two.

## Step 7: Generate the training dataset

1. Type:
   ```
   python generate_dataset.py
   ```
   and press Enter.
2. You should see:
   ```
   Created data/emails.csv with 500 emails (250 spam, 250 ham).
   ```
3. Check File Explorer — you'll now see a new `data` folder inside
   `spam_classifier`, containing `emails.csv`. This file has two
   columns: `text` (the email content) and `label` (`spam` or `ham`).

   **Note:** This script builds a realistic-looking dataset using
   templates so the whole project works without downloading anything.
   If you'd rather train on a real-world dataset later, download the
   "SMS Spam Collection" dataset from Kaggle, save it as
   `data/emails.csv` with columns named `text` and `label`, and skip
   this step.

## Step 8: Train the models

1. Type:
   ```
   python train.py
   ```
   and press Enter.
2. This will:
   - Load `data/emails.csv`
   - Split it into 80% training data / 20% testing data
   - Convert the email text into numbers using **TF-IDF** (a way of
     scoring how important each word is)
   - Train a **Naive Bayes** classifier and print its accuracy
   - Train an **SVM** classifier and print its accuracy
   - Save whichever model scored higher into a new `model` folder, as
     `model/spam_model.joblib` and `model/vectorizer.joblib`
3. You should see accuracy scores close to 1.00 (100%) for both
   models, since the generated dataset has very distinct spam/ham
   wording patterns.

## Step 9: Classify new emails

**Option A — classify one email from the command line:**
```
python predict.py "Congratulations! You have won a free iPhone, click here now!"
```
This prints whether it predicts `SPAM` or `HAM`.

**Option B — interactive mode:**
```
python predict.py
```
This first shows predictions on 4 built-in example emails, then lets
you type your own emails one at a time to classify. Press Enter with
no text to quit.

---

## How it works (short explanation)

1. **TF-IDF Vectorization**: Computers can't understand raw text, so
   we convert each email into a list of numbers. TF-IDF gives higher
   scores to words that appear often in one email but rarely across
   all emails — these words tend to be the most distinguishing ones
   (e.g., "free", "winner", "urgent" for spam).
2. **Naive Bayes**: A simple, fast probabilistic classifier that works
   well for text — it estimates the probability an email is spam
   based on which words appear in it, assuming words are independent
   of each other.
3. **SVM (Support Vector Machine)**: Finds the best boundary line (in
   high-dimensional space) that separates spam emails from ham
   emails, generally very accurate for text classification.
4. Whichever model scores higher on the held-out test set is saved
   and reused by `predict.py`.

## Troubleshooting

- **`'python' is not recognized`**: Python isn't on your PATH — redo
  Step 1 and make sure to check "Add python.exe to PATH" during
  install.
- **`ModuleNotFoundError: No module named 'sklearn'` (or similar)**:
  Your virtual environment isn't active, or Step 6 didn't finish.
  Run `venv\Scripts\activate` then `pip install -r requirements.txt`
  again.
- **`ERROR: Model files not found` when running predict.py**: You
  need to run `python train.py` first — it creates the `model` folder
  that `predict.py` reads from.
