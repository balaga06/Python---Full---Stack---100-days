'''
strings --> Most real world problems are text based
Login systems, chatbots , Input validarions...
'''
'''
a = "Python"
for i in a:
    print(i)
#string traversal

i = 0
while i < len(a):
    print(a[i])
    i += 1

#check palidrome for a give string
#even if you check in reverse order --> Malayalam , madam
n = input()
a = n[::-1]
print(a)
if a == n:
    print("Palindrome")
else:
    print("Not a Palindrome")

n = input()
rev = ""
for i in n:
    rev = i + rev
if rev == n:
    print("Palindrome")
else:
    print("Not a Palindrome")

n = input()
rev = ""
for i in range(len(n)-1,-1,-1):
    rev += n[i]
if rev == n:
    print("Palindrome")
else:
    print("Not a Palindrome")

#Task --> "codegnan" return how many time 'n' is occuring]
#you can take any character --> It should tell the count of it
n  = input()
count = {}
for i in n:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1
print(count)
for key,value in count.items():
    if value > 1:
        print(key , value)

n  = input()
count = {}
for i in n:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1
print(count)                   
for key,value in count.items():
    w = input()
    if w in key:
        print(key,value)
    else:
        print("Given letter not exist in the")

n = input("Enter a string: ").lower()
count = {}
for i in n:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1
print(count)
max_value = max(count.values())
print(max_value)
for key, value in count.items():
    if value == max_value:
        print(key, value)

data = input()
#store the result in dictionary
max_count = 0
max_chars = []
for ch in data: #0(n)
    if ch == " ": #0(1)
        continue
    count = data.count(ch) #0(n)
    #print(count)
    if count > max_count: #0(1)
        max_chars = count
        max_chars = [ch]
        #print(max_count)
        #print(max_chars)
    elif count == max_count and ch not in max_chars: #ch not in max --> 0(k)
        max_chars.append(ch) #0(1)
print(max_count)
print(max_chars) 

#In the above case our time complexity has become 0(n*(n+k)) --> o(n^2)
#we will optimise it it to 0(n) Time and Auxiliary space as 0(1)
#we will assume chars are only alphabets --> 26
data = input()
freq = [0] * 26 #0(1)
#print(freq)
for ch in data:
    if 'a' <=ch <= 'z': #counting characters --> 0(n)
        freq[ord(ch) - ord('a')] += 1
        print(freq)
max_count = max(freq) #0(26) --> 0(1)
print(max_count)
for i in range(26):
    if freq[i] == max_count: #0(26) --> 0(1)
        print(chr(i + ord('a')),max_count)

#regardless of input string length we are always use only 26 slots
#time complexity --> 0(n),space --> 0(1)
'''
n = input("Enter a string: ").lower()
count = {}
for i in n:
    if i.isalpha():
        if i in count:
            count[i] += 1
        else:
            count[i] = 1
print(count)
max_value = max(count.values())
print("Maximum count:", max_value)
for key, value in count.items():
    if value == max_value:
        print(key, value)
