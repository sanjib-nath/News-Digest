#send the mail

import smtplib
from email.message import EmailMessage

from config import SENDER_MAIL, RECIVER_MAIL, SENDER_MAIL_PASSWORD

def send_mail(subject, html):
    mail = EmailMessage()
    mail["From"] = SENDER_MAIL
    mail["To"] = RECIVER_MAIL
    mail["Subject"] = subject
    mail.add_alternative(html, subtype="html")
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(
            SENDER_MAIL,     #type: ignore
            SENDER_MAIL_PASSWORD   #type: ignore
        )

        server.send_message(mail)
