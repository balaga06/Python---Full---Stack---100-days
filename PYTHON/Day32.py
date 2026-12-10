'''
Built - In functions --> math,os,sys,platform,random,time,datetime...

#pip install <module>
import math
#print(help(math)) we can use help(obj) to get complete reference
print(math.ceil(2.1)) #returns the next higher value
print(math.floor(2.1)) #return the lowest valueof given value
print(math.e) #returns exponential value
print(math.exp(2))
print(math.log(2))
print(math.log10(2))
print(math.pi)
print(math.factorial(5))
print(math.pow(3,5)) #returns x**y
print(math.sqrt(5184))
print(math.trunc(6.9))
print(math.modf(5.43)) #returns real and integral part

#os module --> os module provides functions to interact with operating system
import os 
#current directory
print(os.getcwd()) #returns current working directory
print(os.listdir())
for i in os.listdir():
    print(i)

import os
#we can also create a folder and remove a folder
#print(os.mkdir("nikhil"))
#print(os.removedirs("nikhil")) #removes permenently
#print(os.path.exists("nikhil")) #checks for existance

#sys --> System specific parameters and functions
import sys
print(f'Python version: {sys.version}')
print(sys.path)

#platform --> System and Platform Information
import platform
print(platform.system()) #returns os name
print(platform.release()) #returns os release version
print(platform.processor()) #returns processor type

#random --> generating random numbers and choice
import random,time
#print(random.random()) #return a value interval of [0,1)
#To generate random integers
#print(random.randint(1,10)) #returns random integer in [a,b]
#OTP generation

for i in range (10):
    print(random.randint(1000,9999))
    time.sleep(1) #we can keep number of seconds as input

import random
#lets get a word
user = input("enter any - rock,paper,scissors: ").lower()
print(user)
system = random.choice(["rock","paper","scissors"])
print(system)
#task finish th game 
when = ["last year","long back","once upon a time"]
who = ["devara","rocky bhai","bahubali"]
print(f'Here comes the story of {random.choice(who)} and is of {random.choice(when)}')
#task finish the story
'''

 









    
