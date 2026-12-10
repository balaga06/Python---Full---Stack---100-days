'''
Now we will be using email package library to
add subject and to address in the mail...
'''
import smtplib
import email
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
#give from adress, to address, subject
From="nikhilbalaga06@gmail.com"
To="phaneswar369@gmail.com"
Subject="Python Full Stack with AI Classes"
msg=MIMEMultipart()
print(msg)
msg['From']=From
msg['To']=To
msg['Subject']=Subject
body="Hope you guys are following Python Classes,make sure to practice"
msg.attach(MIMEText(body))
#entire message to string format
text=msg.as_string()
#same as previous SMTP usage
server=smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(From,"gbih wmtt ohpc eeia")
server.sendmail(From,To,text)
print("Mail Sent")
server.quit()








