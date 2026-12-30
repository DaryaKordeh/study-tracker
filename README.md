
# Study Tracker
A beginner-friendly command-line app that helps you log your study time, see how much you study each subject, and keep a daily study streak.

## Features

- Log study sessions (subject + minutes)
- See today's total study time
- Summary of each subject with a simple text bar chart
- Study streak counter (days in a row)
- Data is saved automatically in a JSON file, so nothing is lost when you close the program

## Requirements
- Python 3.6 or higher
- No external libraries needed

## How to Run
```bash
git clone https://github.com/<DaryaKordeh>/study-tracker.git
cd study-tracker
python study_tracker.py
```

## Example

```
 Study Tracker 
1. Add study session
2. Today's total
3. Summary by subject
4. Study streak
5. Exit
Choose (1-5): 3

Study summary (each block = 10 minutes)
----------------------------------------
Algorithms              █████████ 90 min
Calculus                ██████ 60 min
English                 ███ 30 min
```

## How It Works

Each study session is stored as a small record:

```json
{ "date": "2026-12-14", "subject": "Algorithms", "minutes": 45 }
```

All records are saved in `study_log.json` in the same folder as the program. The streak is calculated by counting backwards from today until it finds a day without any study session.


## What I Practiced
- Reading and writing files with `json`
- Working with dates using `datetime`
- Lists, dictionaries and sets
- Functions and a menu-driven program
- Input validation with `try / except`

## Future Ideas
- Set a daily study goal and show progress
- Weekly report
- Export the data to CSV
- Add a Pomodoro timer

## Author

**Darya Kordeh** — Computer Engineering student

## License

This project is open source and available under the [MIT License](LICENSE).
