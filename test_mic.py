import sounddevice as sd
import numpy as np

duration = 3  # seconds
samplerate = 44100  # samples per second

print("Recording for 3 seconds...")
try:
    # Record audio
    myrecording = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
    sd.wait()  # Wait until recording is finished

    print("Recording finished. Playing back...")
    # Play back the recording
    sd.play(myrecording, samplerate)
    sd.wait()  # Wait until playback is finished
    print("Playback finished.")

except Exception as e:
    print(f"An error occurred: {e}")
    print("Please check your microphone connection, system sound settings, and microphone permissions.")
    print("On macOS, check System Settings -> Privacy & Security -> Microphone.")

