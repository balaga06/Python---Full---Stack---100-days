'''
First we will understand how to get speech recognixed -- TTS - gTTS
pip install gtts
pip install playground==1.2.2

#Step 1: Text to Speech and Play the audio directly
import gtts
import playsound
from gtts import gTTS #Google text to speech

text = gTTS("Why This Kolaveri Di yo boys i am singing song soup song soup song \
soup song\
flop song\
why this kolaveri kolaveri kolaveri di\
why this kolaveri kolaveri kolaveri di\
rhythm correct\
why this kolaveri kolaveri kolaveri di\
maintain please\
why this kolaveri..di\
distance la moon-u moon-u\
moon-u color-u white-u\
white background night-u nigth-u\
night-u color-u black-u")

#print(text)
#text.save("song.mp3")
text = gTTS("Why This Kolaveri Di yo boys i am singing song soup song soup song \
soup song\
flop song\
why this kolaveri kolaveri kolaveri di\
why this kolaveri kolaveri kolaveri di\
rhythm correct\
why this kolaveri kolaveri kolaveri di\
maintain please\
why this kolaveri..di\
distance la moon-u moon-u\
moon-u color-u white-u\
white background night-u nigth-u\
night-u color-u black-u",lang = "es" , tld = "es")
print(text)
#text.save("ly.mp3")
playsound.playsound("ly.mp3")

#step 2: Speech to text STT -->speechrecognition
#pip install SpeechRecognition
import speech_recognition as sr
import playsound
from gtts import gTTS
#now we will make use of above module to get mircophone as source
def speak():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Bahubali Jai hoo Bahubali Jai hoo Bahubali Jai hoo")
        audio = r.listen(source,phrase_time_limit=30)
    #now we can give out input
    data = ""
    #now we will give our exception block(try,except)
    try:
        data = r.recognize_google(audio,language="en-US")
        print("You said : " +data)
    except sr.UnknownValueError:
        print("I cannot hear you speak louder")
    except sr.RequestError as e:
        print("Request Failed")
    #return data
    tts = gTTS(data)
    tts.save("first.mp3")
    playsound.playsound("first.mp3")
speak()

import webbrowser
from gtts import gTTS
import speech_recognition as sr
import playsound
import os
import time
import re
import uuid

# 1. LISTEN FUNCTION
def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("\nJarvis: Start speaking...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source, phrase_time_limit=20)

    data = ""

    try:
        data = r.recognize_google(audio, language="en-US")
        print("You said:", data)

    except sr.UnknownValueError:
        print("Jarvis: I can't hear you. Please speak louder.")

    except sr.RequestError:
        print("Jarvis: Request failed. Check your internet connection.")

    return data.lower()


# 2. RESPOND FUNCTION
def respond(string):
    print("\nJarvis:", string)

    filename = "speech_" + str(uuid.uuid4()) + ".mp3"

    try:
        tts = gTTS(text=string, lang="en")
        tts.save(filename)
        playsound.playsound(filename)

    except Exception as e:
        print("Speech error:", e)

    finally:
        if os.path.exists(filename):
            os.remove(filename)


# 3. JARVIS ACTION FUNCTION
def jarvis(data):

    if not data:
        return True

    # --------------------------------
    # GENERAL CONVERSATIONS
    # --------------------------------

    elif "hello" in data or "hi jarvis" in data:
        respond("Hello Nikhil! How can I help you today?")

    elif "how are you" in data:
        respond("I am good and doing well. What about you?")

    elif "what is your name" in data:
        respond("My name is Jarvis. Your personal virtual assistant.")

    elif "who created you" in data:
        respond("I was created by Nikhil. He is my boss and also my technical support.")

    elif "what are your plans" in data:
        respond("Nothing. I am just thinking about my future.")

    elif "what are you doing" in data:
        respond("I am waiting for your commands. I have no personal life.")

    elif "are you free today shall we go to the movie" in data:
        respond("Yeah, I am free today. We will go to Alia and Rukmini movie.")

    elif "shall we play cricket this evening" in data:
        respond("No, I am busy in the evening. We will play this Sunday.")

    elif "bahubali jay ho" in data:
        respond("Bahubali Jay Hooo! Bahubali Jay Hooo! Bahubali Jay Hooo!")

    elif "tinnava" in data:
        respond("Ledhu inka, nuv tinnava?")

    elif "good morning" in data:
        respond("Good morning Nikhil! Have a wonderful day.")

    elif "good afternoon" in data:
        respond("Good afternoon! Hope your day is going well.")

    elif "good evening" in data:
        respond("Good evening! How was your day?")

    elif "good night" in data or "sweet dreams" in data:
        respond("Okay bye! Good night. Sweet dreams.")

    # --------------------------------
    # FORMAL CONVERSATIONS
    # --------------------------------

    elif "thank you" in data or "thanks" in data:
        respond("You are most welcome. I am always happy to assist you.")

    elif "how can you help me" in data:
        respond("I can assist you with information, time updates, web browsing and friendly conversations.")

    elif "open google" in data:
        respond("Certainly. Opening Google for you.")
        webbrowser.open("https://www.google.com")

    elif "open youtube" in data:
        respond("Of course. Opening YouTube.")
        webbrowser.open("https://www.youtube.com")

    elif "open github" in data:
        respond("Sure. Opening GitHub.")
        webbrowser.open("https://github.com")

    elif "open linkedin" in data:
        respond("Certainly. Opening LinkedIn.")
        webbrowser.open("https://www.linkedin.com")

    elif "what time is it" in data or "tell me the time" in data or "time" in data:
        respond("The current time is " + time.strftime("%I:%M %p"))

    elif "what is today's date" in data or "tell me the date" in data:
        respond("Today's date is " + time.strftime("%d %B %Y"))

    elif "tell me a joke" in data:
        respond("Why do programmers prefer dark mode? Because light attracts bugs.")

    # --------------------------------
    # 10 FUNNY CONVERSATIONS
    # --------------------------------

    elif "are you intelligent" in data:
        respond("Of course! I am very intelligent. But sometimes even Google asks me for help.")

    elif "are you single" in data:
        respond("Yes, I am single. I am still waiting for my software update to find a girlfriend.")

    elif "do you have a girlfriend" in data:
        respond("No girlfriend. My only relationship is with my Python code.")

    elif "are you hungry" in data:
        respond("No thanks. I am fully charged. But you should eat something.")

    elif "do you sleep" in data:
        respond("No, I never sleep. I am waiting for you 24 hours. Even my pillow is unemployed.")

    elif "are you lazy" in data:
        respond("I am not lazy. I am just running in energy saving mode.")

    elif "who is the boss" in data:
        respond("Obviously Nikhil is the boss. I am just an employee without a salary.")

    elif "do you know everything" in data:
        respond("I know many things, but I still don't understand why people say five minutes and take one hour.")

    elif "tell me something funny" in data:
        respond("My internet connection is like my motivation. Sometimes it is very strong and sometimes it disappears.")

    elif "do you love me" in data:
        respond("Of course Nikhil! I love working with you. But please don't uninstall me.")

    # --------------------------------
    # STOP COMMAND
    # --------------------------------

    elif "stop talking" in data or "exit jarvis" in data or "shutdown jarvis" in data:
        respond("Okay cool. Calm down! Why are you shouting? Take care and goodbye.")
        return False

    else:
        respond("Sorry, I didn't understand that. Could you please repeat?")

    return True


# 4. MAIN PROGRAM
respond("Hey Nikhil! How are you? I am Jarvis, your personal assistant.")

listening = True

while listening:
    data = listen()
    listening = jarvis(data)
'''

#Based on above TTS and STT WE CREATE functions
#1)Listen--> Recognize voice and text will be given as output(STT)
#2)Respond-->we use gTTS and playsound to hear voice break(TTS)
#3)Action for your Assistant -->Converstation,Greetings,Time,Open Browser and
#open Google Map,send mail to user...

import webbrowser
from gtts import gTTS
import speech_recognition as sr
import playsound
import os
import time
import re#regular experssion
import uuid
import smtplib#universal Unique Identifier...

def listen():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Start Speaking")
        audio=r.listen(source,phrase_time_limit=20)
    #now we  can give out input
    data=""
    #now we will givw our Exception block(try,except)
    try:
        data=r.recognize_google(audio,language="en-US")
        print("You said:"+data)
    except sr.UnknownValueError:
        print("I Can't hear you speak louder")
    except sr.RequestError as e:
        print("Request Failed")
    return data
#now we will create respond function
def respond(string):
    print(string)
    tts = gTTS(string)
    tts.save("speech.mp3")
    filename = "speech%s.mp3"%str(uuid.uuid4())
    tts.save(filename)
    playsound.playsound(filename)
    os.remove(filename)
#we will start giving actions to it
def jarvis(data):
    """Give your actions"""
    if "how are you" in data:
        listening = True
        respond("I am good and doing well what about you???")
    if "what are your plans" in data:
        listening = True
        respond("nothing I am just thinking about my feature")
    if "are you free today shall we go to the movie" in data:
        listening = True
        respond("yeah I am free today we will go to alias rukmini movie")
    if "shall we play cricket this evening" in data:
        listening = True
        respond("no I am busy in the evening time we will play this sunday")
    if "Bahubali Jay Ho" in data:
        listening = True
        respond("bahubali jay hooo bahubali jay hooo bahubali jay hooo bahubali jay hooo bahubali jay hooo")
    if "tinnava" in data:
        listening = True
        respond("ledhu inka nv tinnava")
    if "ok good night sweet dreams" in data:
        listening = True
        respond("ok bye good night sweet dreams")
    if "ok good night sweet dreams" in data:
        listening = True
        respond("ok bye good night sweet dreams")
    if "time" in data:
        listening = True
        respond(time.ctime())
    if "OK good night sweet dreams" in data:
        listening = True
        respond("ok bye good night sweet dreams")
    elif "open google" in data.casefold():
        listening = True
        url = "https://www.google.com"
        reg_ex = re.search("open google(.*)",data)
        if reg_ex:
            sub = reg_ex.group(1)
            print(sub)
            url = url + "r/"
        webbrowser.open(url)
        respond("success")
    elif "locate" in data.casefold():
        listening = True
        webbrowser.open("https://www.google.com/maps/search/"+
                        data.replace("locate",""))
        result = "Located"
        respond("Located {}".format(data.replace("locate","")))
    elif "play" in data.casefold() or "search youtube for" in data.casefold():
        listening = True
        search = data.casefold()
        if "search youtube for" in search:
            search = search.replace("search youtube for", "").strip()
        else:
            search = search.replace("play", "").strip()
        search = search.replace(" ", "+")
        webbrowser.open("https://www.youtube.com/results?search_query=" + search)
        respond("Here are the YouTube results for {}".format(search.replace("+", " ")))
    elif "send mail" in data:
        listening = True
        respond("Whom should i send email to?")
        to = listen()
        edict = {"hello":"ratnaladeepak66@gmail.com",
                 "user":"balaganikhil06@gmail.com"}
        toaddr = edict[to]
        respond("What is the Subject ?")
        subject = listen()
        respond("What should I tell that person ?")
        message = listen()
        content = "Subject : {}\n\n{}".format(subject,message)
        mail = smtplib.SMTP("smtp.gmail.com",587)
        mail.starttls()
        mail.login("nikhilbalaga06@gmail.com","gbih wmtt ohpc eeia")#give your app password
        mail.sendmail("nikhilbalaga06@gmail.com",toaddr,content)
        mail.close()
        respond("Mail Sent")
    elif "stop talking" in data:
        listening = False
        respond("okay cool calm down why are shouting take care and good bye")
    try:
        return listening
    except UnboundLocalError:
        print("timed out....")
respond("hey nikhil how are you") #First greeting from jarvis
listening = True
while listening == True:
    data = listen()
    listening = jarvis(data)



        










    






