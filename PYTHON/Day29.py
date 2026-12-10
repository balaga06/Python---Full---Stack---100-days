'''#exception handling --It is the machanism in python
#Runtime Errors or Exceptions
#Exception is an event that occurs during the execution of a program
#which disrupts its normal flow...

#TypeError,ValueError,IndexError,AttributeError,KeyError,ZeroDivisionError.

#We will be using try,Except and finally

Syntax:
try: #You write code which may cause an error
       #Code that raises an expection
except ExceptionType: #it handles the error if it occurs
        #Code to handle the Exception

#Basic Exception Handling
a,b=5,0
try:
    result =a/b
    print(result)
except Exception as e:
    print(e)

#Exception Handling

#a,b=map(int,input("Enter the value:").split())
#print(a,b)
try:
    a,b=map(int,input("Enter the value:").split())
    #print(a,b)
    result=a/b
    print(f'Answer is {result}')
except Exception as e:
    print(f'Error is {e}')


#Multiple Exception Handling Blocks

#a,b=map(int,input("Enter the value:").split())
#print(a,b)
try:
    a,b=map(int,input("Enter the value:").split())
    #print(a,b)
    result=a/b
    print(f'Answer is {result}')
except ValueError:
    print("values should be only 2 and only integers" )
except ZeroDivisionError:
    print("Cannot divide by Zero")
except NameError:
    print("Sariga Chusi Rayyu ra jaffa")

try:
    subjects=['Python',45,'SQL',44]
    print(subjects[4])
    subjects.append("SOFT")
    print(subjects[5])
except Exception as e:
    print(e)
except IndexError:
    print("make sure to check the length")
except NameError:
    print("change the spelling")
except AttributeError:
    print("check the method properly")
finally:
    print("Anyways this will be printed...")

#Catching multiple Exceptions Together
try:
    value = int(input("Enter a value :"))
    #result = 10/value #check this case
    f = 10/value
    print(f)
except (ValueError,ZeroDivisionError,NameError) as e:
    print(e)

#Raising Exception
#you can raise exceptions intentionally using raise keyword
value = 2
if value < 0:
    raise ValueError("Value cannot be negative")
else:
    print("Done")
    
Custom Error Messages:
try:
    raise Exception("Custom Error Message")
except Exception as e:
    print(e)

try:
    value = -15
    if value < 0 or value  in [1,20]:
        raise Exception("value is negative")
except Exception as e:
    print(e)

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
'''








    

