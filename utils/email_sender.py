import smtplib
from email.mime.text import MIMEText


def send_verification_code(to_email, code):
    smtp_user = "toychiyevozodbek647@gmail.com"
    smtp_password = "eptw zuny ppmf aikh"
    msg = MIMEText(f"Sizning tasdiqlash kodingiz: {code}")
    msg["Subject"] = "Email tasdiqlash"
    msg["From"] = smtp_user
    msg["To"] = to_email

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(smtp_user, smtp_password)
        server.send_message(msg)
