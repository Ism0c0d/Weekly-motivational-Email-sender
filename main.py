import json
import random
import smtplib
from email.message import EmailMessage
import datetime as dt
import os

EMAIL = os.getenv("EMAIL_USER")
PW = os.getenv("EMAIL_PASS")
RECIPIENT = os.getenv("EMAIL_TO", "recipientemail@email.com")

def line_chooser():
    with open("quotes.txt", "r") as file:
        n = 0
        for line in file:
            chosen_line = line.strip()
            n+=1
            if random.randint(0,10) == 3:
                break
    return chosen_line, n

def is_quote_full():
    with open("quotes.txt","r") as file:
        number_of_quotes = 0
        for line in file:
            number_of_quotes +=1
    try:
        with open("file.json", "r") as file:
            data = json.load(file)
            quotes_used = len(data)
            if number_of_quotes == quotes_used:
                return True
            else:
                return False
    except (FileNotFoundError, json.decoder.JSONDecodeError):
        return False

def quote_saver():
    quote_full = is_quote_full()
    if quote_full:
        return False, "N/A", "N/A"
    else:
        while True:
            line, line_number = line_chooser()
            new_entry ={line_number: line}
            quote, author = line.split("-")
            try:
                with open("file.json", "r") as file:
                    data = json.load(file)
                    if str(line_number) in data:
                        continue
            except (FileNotFoundError, json.decoder.JSONDecodeError):
                data = {}
            data.update(new_entry)
            with open("file.json", "w") as file:
                json.dump(data,file,indent=2)
            return True, author.strip(), quote.strip()

def email_sender():
    quote_found, author, quote = quote_saver()
    if quote_found:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(EMAIL,PW)
            msg = EmailMessage()
            msg["From"] = EMAIL
            msg["To"] = RECIPIENT
            msg["Subject"] = f"Quote from {author}"
            msg.set_content(quote)
            server.send_message(msg)
    else:
        print("The quote file is full empty it or put more quotes")

if dt.datetime.now().weekday() == 0:
    email_sender()








