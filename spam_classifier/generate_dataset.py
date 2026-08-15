"""
generate_dataset.py
--------------------
Creates a labeled dataset of emails (spam vs ham) and saves it as data/emails.csv.

This uses template + random-word combination to build a realistic-looking dataset
so the whole project works offline with no downloads. If you want to use a REAL
dataset instead (recommended once this pipeline works), download the "SMS Spam
Collection" dataset from Kaggle, rename its two columns to `label` and `text`,
save it as data/emails.csv, and skip running this script.
"""

import os
import random
import csv

random.seed(42)

# ---------- Building blocks for SPAM emails ----------
spam_openers = [
    "CONGRATULATIONS!", "URGENT NOTICE:", "WINNER ALERT:", "ACT NOW:",
    "Dear Valued Customer,", "FINAL REMINDER:", "You have been selected!",
    "LIMITED TIME OFFER:", "ATTENTION:", "Hello Friend,",
]

spam_bodies = [
    "You have won a {prize} worth ${amount}! Click here to claim your prize now.",
    "Your account will be suspended unless you verify your details immediately at this link.",
    "Get {percent}% off all products today only! Buy now before the offer expires.",
    "Earn ${amount} per week working from home. No experience needed, sign up now!",
    "You have been pre-approved for a loan of ${amount}. Apply now with no credit check.",
    "Claim your free {prize} today! Just pay a small shipping fee to receive it.",
    "Your package could not be delivered. Confirm your address here to reschedule.",
    "Hot singles in your area want to meet you tonight! Click to view profiles.",
    "This is not a scam! Wire ${amount} today and double your money in 24 hours.",
    "Your PayPal account has been limited. Verify your identity now to avoid closure.",
    "Free {prize} giveaway ends tonight! Enter your details to claim yours.",
    "Lose {percent}% of your body weight in one week with this one weird trick!",
    "You are the lucky winner of our monthly lottery draw. Reply with your bank details.",
    "Buy cheap medication online without a prescription, discreet shipping guaranteed.",
    "Increase your income by ${amount} a month with this simple investment opportunity.",
]

spam_fillers = [
    "Click the link below to proceed.", "Offer valid for the next 24 hours only.",
    "Do not miss this once in a lifetime opportunity.", "Limited slots available, act fast!",
    "Reply YES to confirm and receive your reward.", "No purchase necessary, terms apply.",
    "Visit our website now to complete your claim.", "This message was sent to a lucky winner.",
]

prizes = ["iPhone 16", "gift card", "laptop", "vacation package", "smart watch", "cash prize", "gaming console"]

# ---------- Building blocks for HAM (normal) emails ----------
ham_openers = [
    "Hi team,", "Hey,", "Hello,", "Dear Professor,", "Hi Mom,", "Good morning,",
    "Hi all,", "Hello everyone,", "Dear Sir/Madam,", "Hi there,",
]

ham_bodies = [
    "Just checking in to see how the project is going. Let me know if you need anything.",
    "Can we reschedule our meeting to {day} afternoon? I have a conflict in the morning.",
    "Attached is the report you asked for. Let me know if any changes are needed.",
    "Thanks for your help yesterday, I really appreciate it.",
    "I will be out of office next {day}, please reach out to my manager for anything urgent.",
    "Could you please review the attached document before our call tomorrow?",
    "Reminder that the assignment is due on {day}. Let me know if you have questions.",
    "The lecture notes from today's class have been uploaded to the portal.",
    "Let's grab lunch this {day} if you're free, would love to catch up.",
    "Please find attached the invoice for last month's services.",
    "I have updated the spreadsheet with the latest numbers, take a look when you can.",
    "Happy birthday! Hope you have a wonderful day.",
    "Following up on our conversation from last week, do you have any updates?",
    "The internship application deadline has been extended to next {day}.",
    "Can you send me the notes from the meeting? I had to leave early.",
]

ham_fillers = [
    "Thanks in advance.", "Let me know your thoughts.", "Talk soon.",
    "Looking forward to hearing from you.", "Have a great week.",
    "Please let me know if this works for you.", "Best regards.",
]

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]


def make_spam():
    opener = random.choice(spam_openers)
    body = random.choice(spam_bodies).format(
        prize=random.choice(prizes),
        amount=random.choice([50, 100, 250, 500, 1000, 5000, 10000]),
        percent=random.choice([20, 30, 50, 70, 90]),
    )
    filler = random.choice(spam_fillers)
    return f"{opener} {body} {filler}"


def make_ham():
    opener = random.choice(ham_openers)
    body = random.choice(ham_bodies).format(day=random.choice(days))
    filler = random.choice(ham_fillers)
    return f"{opener} {body} {filler}"


def main():
    n_per_class = 250  # 250 spam + 250 ham = 500 emails total
    rows = []
    for _ in range(n_per_class):
        rows.append((make_spam(), "spam"))
    for _ in range(n_per_class):
        rows.append((make_ham(), "ham"))

    random.shuffle(rows)

    os.makedirs("data", exist_ok=True)
    out_path = os.path.join("data", "emails.csv")
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["text", "label"])
        writer.writerows(rows)

    print(f"Created {out_path} with {len(rows)} emails "
          f"({n_per_class} spam, {n_per_class} ham).")


if __name__ == "__main__":
    main()
