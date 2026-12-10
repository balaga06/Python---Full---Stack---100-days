'''
Now we will be using email package library to
add subject, to address along with file attachment in the mail...
'''
import smtplib
import email
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os
#give from address, to address, subject and also app password
From="nikhilbalaga06@gmail.com"
To="phaneswar369@gmail.com"
Subject="Email Automation using Python-Single User with Attachment"
app_password="gbih wmtt ohpc eeia"
body='In ths project we will understand how Python is useful in real world application'
msg=MIMEMultipart()
#print(msg)
msg['From']=From
msg['To']=To
msg['Subject']=Subject
msg.attach(MIMEText(body))
#now we need to attach a file
attach="SportsHub Admin Dashboard.png"3
msg.attach(MIMEText(body))
#now we need to get the file headers
part=MIMEBase('application','octet-stream')
#print(part)
part.set_payload(open(attach,'rb').read())
#once we set payload we need encode the data..
encoders.encode_base64(part)
part.add_header('Content-Disposition',
                           'attachment;filename="%s" '
                          %(os.path.basename(attach)))
msg.attach(part)
#finally convert to string
text=msg.as_string(part)
#same as previous SMTP usage
server=smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(From,app_password)
server.sendmail(From,To,text)
print("Mail Sent")
server.quit()

#Task: Bulk mails using Python ---> Use csv module to read mails from
#.csv file and send mails to multipleusers
