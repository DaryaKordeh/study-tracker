# Study Tracker - ردیاب مطالعه
# Author: Darya Kordeh
# برنامه‌ای برای ثبت زمان مطالعه هر درس، دیدن آمار و نگه داشتن رکورد روزهای پشت سر هم

import json
import os
from datetime import date, timedelta

FILE_NAME = "study_log.json"  # فایلی که اطلاعات در آن ذخیره می‌شود


def load_data():
    """اطلاعات قبلی را از فایل می‌خواند. اگر فایل نبود، لیست خالی برمی‌گرداند."""
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


def save_data(sessions):
    """همه جلسه‌های مطالعه را در فایل ذخیره می‌کند."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(sessions, file, indent=2, ensure_ascii=False)


def get_positive_int(message):
    """از کاربر یک عدد صحیح مثبت می‌گیرد."""
    while True:
        try:
            number = int(input(message))
            if number > 0:
                return number
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def add_session(sessions):
    """یک جلسه مطالعه جدید ثبت می‌کند."""
    subject = input("Subject: ").strip()
    if subject == "":
        print("Subject cannot be empty.")
        return

    minutes = get_positive_int("Minutes studied: ")
    sessions.append({
        "date": str(date.today()),
        "subject": subject,
        "minutes": minutes,
    })
    save_data(sessions)
    print(f"Saved: {minutes} minutes of {subject}.")


def show_today(sessions):
    """مجموع مطالعه امروز را نشان می‌دهد."""
    today = str(date.today())
    total = sum(s["minutes"] for s in sessions if s["date"] == today)
    print(f"\nToday you studied {total // 60}h {total % 60}min.")


def show_summary(sessions):
    """مجموع زمان هر درس را با یک نمودار ساده نشان می‌دهد."""
    if len(sessions) == 0:
        print("\nNo study sessions yet.")
        return

    # جمع زمان هر درس را در یک دیکشنری نگه می‌داریم
    totals = {}
    for s in sessions:
        subject = s["subject"]
        totals[subject] = totals.get(subject, 0) + s["minutes"]

    print("\nStudy summary (each block = 10 minutes)")
    print("-" * 40)
    for subject, minutes in sorted(totals.items(), key=lambda item: item[1], reverse=True):
        bar = "█" * (minutes // 10)
        print(f"{subject:<15} {bar} {minutes} min")


def get_streak(sessions):
    """تعداد روزهای پشت سر هم مطالعه را حساب می‌کند."""
    study_days = set(s["date"] for s in sessions)
    day = date.today()

    # اگر امروز هنوز مطالعه نکرده، از دیروز شروع به شمارش می‌کنیم
    if str(day) not in study_days:
        day -= timedelta(days=1)

    streak = 0
    while str(day) in study_days:
        streak += 1
        day -= timedelta(days=1)
    return streak


def show_streak(sessions):
    streak = get_streak(sessions)
    print(f"\nYour current streak: {streak} day(s) in a row 🔥")


def show_menu():
    print("\n===== Study Tracker =====")
    print("1. Add study session")
    print("2. Today's total")
    print("3. Summary by subject")
    print("4. Study streak")
    print("5. Exit")


def main():
    sessions = load_data()

    while True:
        show_menu()
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            add_session(sessions)
        elif choice == "2":
            show_today(sessions)
        elif choice == "3":
            show_summary(sessions)
        elif choice == "4":
            show_streak(sessions)
        elif choice == "5":
            print("Keep going. See you tomorrow!")
            break
        else:
            print("Invalid choice. Please enter 1-5.")


# برنامه از اینجا شروع می‌شود
if __name__ == "__main__":
    main()
