'''
#File handling --> open()

#File and Directory operations are essential to store the data
#Python provides built - in function -- open()

#mode of operations -- 'r','w','r+','w+'
#open(filename,mode) default mod 'r'

try:
    file = open('file.txt',"r")
    print(file)
    #print(file.read()) #reads the entire content
    #print(file.readline()) #reads a single line
    print(file.readlines()) #read all lines into a list
except Exception as e:
    print(e)

f = open('file.txt')
print(f.read())

#Best practice is we will use with statement
with open('file.txt','r') as file:
    print(file)
    print(file.read())

#writing a file
#'w' mode will create a new file if not existing , else if already exists it will override the content
f = open('file.txt','w')
print(f)
f.write("Best practice is we will use with statement")
f.close()

f = open('code.txt','w')
print(f)
f.write("Best practice is we will use with statement")
f.write("\nCodegnan")
logs = ['\n First ID','\n second  ID','\n Third ID']
#f.write(logs) #it need only text
f.writelines(logs) #writelines(iterable) --> writes an iterable of strings (such as list or tuple)
f.close()
print("Done")

subject = ['python\n','sql\n','dsa']
with open("qwerty.txt",'w') as file:
    file.writelines(subject)
    #print(file.read()) #IO error
#when we use with block, we need not use close()

#Appending to a file --> If file is already existing no change u can add the content if not new file will be created
with open('code.txt','a') as file:
    file.write("\n If file is already existing no change u can add the content if not new file will be created")
    file.writelines(["f.writelines(logs) #writelines(iterable) --> writes an iterable of strings (such as list or tuple)"])
    #print(file.read())

#usecase: Logging system
def log_activity(activity):
    """user logs to be stored"""
    try:
            with open('log.txt','a') as log_file:
                log_file.write(activity+'\n')
                log_file.read() #it will get into except block
    except Exception as e:
        print(e)
    finally:
        print("File handling is important")
log_activity("vinay logged in for AI mock interview")
log_activity("vijay logged in for AI mock interview")
log_activity("deppak logged in for AI mock interview")
log_activity("vikas logged in for AI mock interview")
log_activity("balu logged in for AI mock interview")

#r+-->read and write-->preserve the existing content(data),
#new writes overwrite the character from the start of the cursor...

with open('saketh.txt','r+') as file:
    file.write("Testing phase")
    print(file.read())

with open('log.txt','r+') as log_file:
    print(log_file.read())
    log_file.write("End of class")

#Now we will perfrom write first then read later

with open('log.txt','r+') as file:
    file.write("PFS_VSP_007")
    print(file.read())
    
#In the above case we are performing write first content is overwritten from start of the cursor and when u read it remaining
#content will be shown
#use case: modifying or updating parts of an existing file
'''
