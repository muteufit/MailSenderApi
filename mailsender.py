import smtplib
from email.message import EmailMessage


def sendMail(email, password, subject, body,  reciever):
    msg = EmailMessage()
    msg['From'] = email
    msg['To'] = reciever
    msg['Subject'] = 'Testing'
    msg.set_content(body)
    msg.add_alternative("""\
    <!DOCTYPE html>
    <html>
        <body>
            <h1 style="color:SlateGray;">{0}</h1>
        </body>
    </html>
    """.format(body), subtype='html')
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(email, password)
        smtp.send_message(msg)
