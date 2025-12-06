# giri/wakeword.py

import os
import queue
import sounddevice as sd
import json
from vosk import Model, KaldiRecognizer

# Load Vosk model once
model_path = os.path.join(os.path.dirname(__file__), "vosk-model-small-en-us-0.15")
model = Model(model_path)
recognizer = KaldiRecognizer(model, 16000)
q = queue.Queue()

def callback(indata, frames, time, status):
    if status:
        print(status)
    q.put(bytes(indata))

def listen_for_wakeword():
    """Listens for the phrase 'hey giri' and returns True if detected."""
    try:
        with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                               channels=1, callback=callback):
            print("🔎 Waiting for wake word 'hey google'...")
            while True:
                data = q.get()
                if recognizer.AcceptWaveform(data):
                    result = json.loads(recognizer.Result())
                    text = result.get("text", "")
                    print(f"Vosk recognized (final): '{text}'") # <--- ADD THIS LINE
                    if "hey google" in text:
                        print("🟢 Wake word detected!")
                        return True
                else:
                    partial_result = json.loads(recognizer.PartialResult())
                    partial_text = partial_result.get("partial", "")
                    if partial_text: # Only print if there's actual partial text
                        print(f"Vosk recognized (partial): '{partial_text}'") # <--- ADD THIS LINE
    except Exception as e:
        print(f"Wake word error: {e}")
        return False