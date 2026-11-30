import smtplib
import os
from dotenv import load_dotenv
from email.message import EmailMessage
from pathlib import Path

load_dotenv(Path(__file__).parent / "mail.env") 

def vorbereitung():
    print(repr(os.getenv('SMTP_HOST')), repr(os.getenv('SMTP_PORT')))
    scan = smtplib.SMTP(os.getenv('SMTP_HOST'), (os.getenv('SMTP_PORT')))
    scan.starttls()
    anmeldung(scan)

    
def anmeldung(scan):
    sender_id = os.getenv('SMTP_USER')
    sender_passwort = os.getenv('SMTP_PASS')
    scan.login(sender_id, sender_passwort)
    sende_mail(scan, sender_id)

    
def sende_mail(scan, sender_id):
    an_wen = input("Empfänger G-Mail: ")
    msg = EmailMessage()
    msg['from'] = sender_id
    msg['to'] = an_wen
    msg['Subject'] = input("Betreff: ")
    msg.set_content(input('Was soll in der E-Mail stehen: '))
    scan.send_message(msg)


if __name__ == "__main__":
    vorbereitung()