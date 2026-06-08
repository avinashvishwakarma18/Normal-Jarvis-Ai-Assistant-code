# ==============================
# ADVANCED JARVIS AI ASSISTANT
# ==============================

# Install Required Libraries:
# pip install pyttsx3 SpeechRecognition wikipedia pywhatkit pyjokes

import os
import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import pywhatkit
import pyjokes
from google import genai

# ==============================
# VOICE ENGINE
# ==============================
client = genai.Client(api_key='AIzaSyDjXGShW8tDNAzVWpnnE5Pd0CGFV3Yxlvw')
response=client.models.generate_content(model='gemini-2.5-flash', contents= 'How Are You')
print(response.text)
"""engine = pyttsx3.init()

voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

engine.setProperty('rate', 170)"""

engine = pyttsx3.init('sapi5')

voice = engine.getProperty('voices')

engine.setProperty('voice', voice[0].id)

engine.say("Hi, i am Jarvis made by Avinash, how can i help you")
engine.runAndWait()

# ==============================
# SPEAK FUNCTION
# ==============================

def speak(audio):
    print("JARVIS:", audio)
    engine.say(audio)
    engine.runAndWait()



# ==============================
# WISH USER
# ==============================

def wish():
    hour = int(datetime.datetime.now().hour)

    if hour >= 0 and hour < 12:
        speak("Good Morning Sir")

    elif hour >= 12 and hour < 18:
        speak("Good Afternoon Sir")

    else:
        speak("Good Evening Sir")

    speak("I am Jarvis. How can I help you?")

# ==============================
# TAKE COMMAND
# ==============================

def take_command():

    r = sr.Recognizer()

    with sr.Microphone() as source:

        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')

        print(f"You said: {query}")

    except Exception:
        speak("Please say that again")
        return "none"

    return query.lower()

# ==============================
# MAIN PROGRAM
# ==============================

if __name__ == "__main__":

    wish()

    while True:

        query = take_command()

        # ======================
        # TIME
        # ======================

        if 'time' in query:

            strTime = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"Sir, the time is {strTime}")

        # ======================
        # DATE
        # ======================

        elif 'date' in query:

            date = datetime.datetime.now().strftime("%d %B %Y")
            speak(f"Today's date is {date}")

        # ======================
        # OPEN GOOGLE
        # ======================

        elif 'open google' in query:

            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        # ======================
        # OPEN YOUTUBE
        # ======================

        elif 'open youtube' in query:

            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        # ======================
        # OPEN CHATGPT
        # ======================

        elif 'open chat g p t' in query or 'open chatgpt' in query:

            speak("Opening Chat GPT")
            webbrowser.open("https://chat.openai.com")

        # ======================
        # SEARCH GOOGLE
        # ======================

        elif 'search' in query:

            search = query.replace("search", "")

            speak(f"Searching {search}")

            webbrowser.open(
                f"https://www.google.com/search?q={search}"
            )

        # ======================
        # PLAY SONG
        # ======================

        elif 'play' in query:

            song = query.replace('play', '')

            speak(f"Playing {song}")

            pywhatkit.playonyt(song)

        # ======================
        # WIKIPEDIA
        # ======================

        elif 'who is' in query or 'what is' in query:

            speak("Searching Wikipedia")

            try:
                results = wikipedia.summary(query, sentences=2)

                speak(results)

            except:
                speak("Sorry, I could not find anything")

        # ======================
        # JOKE
        # ======================

        elif 'joke' in query:

            joke = pyjokes.get_joke()

            speak(joke)

        # ======================
        # HELLO
        # ======================

        elif 'hello' in query:

            speak("Hello Sir, how are you?")

        # ======================
        # YOUR NAME
        # ======================

        elif 'your name' in query:

            speak("My name is Jarvis")

        # ======================
        # EXIT
        # ======================

        elif 'exit' in query or 'stop' in query or 'bye' in query:

            speak("Goodbye Sir")
            break

        # ======================
        # UNKNOWN COMMAND
        # ======================

        else:

            speak("I did not understand that")