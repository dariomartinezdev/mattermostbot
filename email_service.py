import smtplib
from email.message import EmailMessage
from config import SMTP_CONFIG

def send_mfa_email(to_email, code):

    msg = EmailMessage()
    msg["Subject"] = "Código MFA"
    msg["From"] = SMTP_CONFIG["user"]
    msg["To"] = to_email

    msg.set_content(f"Tu código MFA es: {code}")

    with smtplib.SMTP(SMTP_CONFIG["host"], SMTP_CONFIG["port"]) as server:
        server.starttls()
        server.login(
            SMTP_CONFIG["user"],
            SMTP_CONFIG["password"]
        )
        server.send_message(msg)
