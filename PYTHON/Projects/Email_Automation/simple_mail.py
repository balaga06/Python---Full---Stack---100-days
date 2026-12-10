'''
Email Automation using Python --> set up Gmail App password ( 2- step verification )
--> we create a project specific password

we will be using STMP Library (simple mail transfer protocol)

import smtplib
#Now we need to connect to the server -- Gmail
server = smtplib.SMTP("smtp.gmail.com",587)
print(server)
#Start the connection
server.starttls()
#give your login credentials
server.login("nikhilbalaga06@gmail.com","gbih wmtt ohpc eeia")
print("success")
#give your desired message
message = "This is the First mail sent using Python chusindhi chalu close cheyyyy"
server.sendmail("nikhilbalaga06@gmail.com",
                "balakrishnauddandam@gmail.com",message)
server.close()
print("Mail Sent")
'''
