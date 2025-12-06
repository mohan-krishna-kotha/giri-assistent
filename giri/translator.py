# giri/translator.py

from googletrans import Translator
from giri.utils import talk

translator = Translator()

def translate(command):
    try:
        if "to telugu" in command:
            text = command.replace("translate", "").replace("to telugu", "").strip()
            result = translator.translate(text, dest="te")
            talk(f"In Telugu: {result.text}")

        elif "to hindi" in command:
            text = command.replace("translate", "").replace("to hindi", "").strip()
            result = translator.translate(text, dest="hi")
            talk(f"In Hindi: {result.text}")

        else:
            talk("Please specify the language to translate to. Example: 'Translate I love you to Hindi'")

    except Exception as e:
        talk("Translation failed due to a network issue or unsupported language.")
