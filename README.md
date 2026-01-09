# Motivational Quotes Emailer (Weekly)

A Python script that selects a random motivational quote from a text file, avoids repeating previously sent quotes by tracking them in a JSON file, and sends the quote via email using Gmail SMTP. The script is designed to be run automatically every Monday (for example, using Windows Task Scheduler).

---

## Features
- Random quote selection from a text file
- Prevents duplicate quotes using persistent JSON storage
- Sends emails via Gmail SMTP (TLS / port 587)
- Safeguard to run only on Mondays using `datetime`
- No third-party libraries required (standard library only)

---

## Requirements
- Python 3.10+ recommended
- A Gmail account with **App Passwords** enabled (required for SMTP)

---

## Project Structure
├── main.py

├── quotes.txt

├── file.json # Created automatically after first run

└── README.md
## Quote File Format (`quotes.txt`)
Each line must follow this format:

Discipline is choosing between what you want now and what you want most - Abraham Lincoln

Small daily improvements lead to stunning results - Robin Sharma
---

## Environment Variables (Recommended)

Do **not** hardcode credentials in the script. Use environment variables instead.

### Windows (PowerShell)
setx EMAIL_USER "your_email@gmail.com"
setx EMAIL_PASS "your_gmail_app_password"
setx EMAIL_TO "recipient_email@example.com"

### Running the Script Manually
From the project directory:
python main.py

If today is Monday, an email will be sent.

If not, the script will safely exit without sending anything.

## Automating with Windows Task Scheduler

1. Open Task Scheduler

2. Click Create Task

3. Set a Weekly trigger → Monday

4. Action: Start a program

## Program/script
C:\Users\<YOUR_USER>\AppData\Local\Programs\Python\Python313\python.exe

## Add arguments
"C:\path\to\your\project\main.py"

## Start in
C:\path\to\your\project

Note: Paths containing spaces must be wrapped in quotes.

The internal datetime check acts as a safety guard in case the task is triggered incorrectly or the script is run manually.

## How Duplicate Prevention Works

- Each quote is associated with its line number

- Used quotes are stored in file.json

- Once all quotes are used, the script stops sending emails until more quotes are added

## Common Issues
- SMTP authentication error → Ensure you are using a Gmail App Password
- File not found → Make sure Start in is set correctly in Task Scheduler
- No email sent → Confirm the script is running on Monday

## License
MIT License