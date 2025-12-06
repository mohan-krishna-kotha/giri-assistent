# giri/core.py

import pywhatkit
import datetime
import wikipedia
import pyjokes
import sys
import json
import sounddevice as sd
import os
from vosk import Model, KaldiRecognizer # Ensure Model and KaldiRecognizer are imported

from giri.utils import talk
from giri.weather import get_weather
from giri.news import get_news
from giri.whatsapp import send_whatsapp
from giri.memory import remember, recall
from giri.translator import translate

# Load Vosk speech recognition model
model_path = os.path.join(os.path.dirname(__file__), "vosk-model-small-en-us-0.15")
model = Model(model_path)
recognizer = KaldiRecognizer(model, 16000)

def take_command():
    talk("🎧 Listening via Vosk...")
    try:
        with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16', channels=1) as stream:
            print("🗣️ You may speak now...")
            while True:
                data, overflowed = stream.read(4000) # <--- CHANGED: Get both data and overflow status
                data = bytes(data) # <--- CHANGED: Convert the buffer directly to bytes
                if recognizer.AcceptWaveform(data):
                    result = json.loads(recognizer.Result())
                    command = result.get("text", "")
                    if command:
                        print("🗣️ You said:", command)
                        return command.lower()
    except Exception as e:
        print("❌ Microphone error:", e)
        talk("Mic error occurred. Please check your setup.")
        return ""

def run_giri():
    command = take_command()
    if not command:
        return

    try:
        if "play" in command:
            song = command.replace("play", "").strip()
            talk(f"Playing {song} on YouTube 🎶")
            pywhatkit.playonyt(song)

        elif "time" in command:
            time = datetime.datetime.now().strftime("%I:%M %p")
            talk(f"It’s {time} ⏰")

        elif "who is" in command:
            person = command.replace("who is", "").strip()
            try:
                info = wikipedia.summary(person, sentences=1)
                talk(info)
            except wikipedia.exceptions.PageError:
                talk("Sorry, I couldn’t find information about that person on Wikipedia.")
            except wikipedia.exceptions.DisambiguationError as e:
                talk(f"There are multiple results for {person}. Please be more specific. Options include: {e.options[:5]}")
            except Exception as e:
                talk(f"An error occurred while searching Wikipedia: {e}")

        elif "joke" in command:
            talk(pyjokes.get_joke())

        elif "weather" in command:
            city = command.split("in")[-1].strip() if "in" in command else "Hyderabad"
            talk(get_weather(city))

        elif "news" in command:
            talk("Here are today’s top headlines 🗞️")
            headlines = get_news()
            for headline in headlines:
                talk(headline)

        elif "remember" in command:
            fact = command.replace("remember", "").strip()
            remember(fact)
            talk("Got it. I'll remember that.")

        elif "do you remember" in command or "what do you remember" in command:
            memory = recall()
            talk(memory)

        elif "whatsapp" in command:
            send_whatsapp(command)

        elif "translate" in command:
            translate(command)

        elif "exit" in command or "stop" in command:
            talk("Okay bro, see you later 👋")
            sys.exit()

        else:
            talk("I heard you, but I don’t understand that yet 😅")
    except Exception as e:
        talk(f"An unexpected error occurred: {e}")
