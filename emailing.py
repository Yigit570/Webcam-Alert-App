import os, dotenv
import smtplib
from email.message import EmailMessage

dotenv.load_dotenv()
password = os.getenv("PASSWORD")
sender = "info@yigitac.com"
reciever = "info@yigitac.com"

def send_mail(image_path):
    email_message = EmailMessage()
    email_message["Subject"] = "New customer showed up!"
    email_message["From"] = sender
    email_message["To"] = reciever
    email_message.set_content("Hey, we just saw a new customer!")

    with open(image_path, "rb") as file:
        content = file.read()

    email_message.add_attachment(
        content,
        maintype="image",
        subtype="png",
        filename=os.path.basename(image_path)
    )

    server = smtplib.SMTP_SSL("mail.yigitac.com", 465)
    server.login(sender, password)
    server.sendmail(sender, reciever, email_message.as_string())
    server.quit()
