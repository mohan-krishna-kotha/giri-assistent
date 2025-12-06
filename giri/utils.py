# giri/utils.py

import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 170)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[150].id)

def talk(text):
    print("\n🎙️ Google:", text)
    engine.say(text)
    engine.runAndWait()