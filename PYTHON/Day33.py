'''
Time,Datetime modules along with re module...

#time module --> It helps to get the basic time functionalities like
#execution time and along with the current time and so on...

import time
#print(dir(time)) #returns the list of all available methods
#print(time.time()) #seconds since epoch time 1st jan 1970
#Task : execution time
start = time.time()
for i in range(10):
    print(i**2)
end = time.time()
print(f'time taken for execution is {(end-start)*1000} milliseconds')

#current time() --> ctime()
import time
#print(time.ctime()) #returns in string format
#print(time.localtime())
result = time.localtime()
print(result)
d = result.tm_mday #day of the month
m = result.tm_mon
y = result.tm_year
print(f'Today is {d}-{m}-{y}')

#datetime modules --->date and time functionalities,string formatting

import datetime
print(dir(datetime))

#working with dates -->datetime module -->datetime class
from datetime import date
t = date.today() #returns in year month and day of month format
print(t)

#creating a specific data

desired = date(2026,12,26)
print(f'specific desired data : {desired}')

#Extract year,month,day
print("year is",t.year)
print("month is",t.month)
print("day is",t.day)

#Find the day of the week
print("weekday (0-monday,6-sunday):",t.weekday())
print("weekday (0-monday,6-sunday):",desired.weekday())
print("ISO weekday (1-monday,7-sunday):",t.isoweekday())

#working with time -->datetime -->
from datetime import time
#create a specific time
sp_time = time(17,23,35)
print('specific time:',sp_time)
#Extracting hours,minutes
print("hour:",sp_time.hour)
print("minutes:",sp_time.minute)
#print(time.tzname("IST"))

#we can work with both date and time classes from datetime module
from datetime import datetime
now = datetime.now() #datetime stamp
print("current date and time is:",now)

#Formatting date and time --> strftime(),strptime()
#%Y --> Full year ,%m(month (01-12), %d --> day(01-31)
#%A --> Full weekdayname %B --> Full month name
#strftime -- string format of time

f_date = now.strftime("%Y-%m-%d")
print(f_date)
weekdayname = now.strftime("Today is %A and we are in %B")
print(weekdayname)

#strptime -- string point of time(input as string to data format)
date_string = "08-03-2026 17:45:20"
parsed_date = datetime.strptime(date_string,"%d-%m-%Y %H:%M:%S")
print(parsed_date)

#timedelta
from datetime import timedelta
#Adding 7 days
f_date = now + timedelta(days=7)
print(f_date)
p_date = now - timedelta(days=7,hours=2)
print(p_date)
'''


