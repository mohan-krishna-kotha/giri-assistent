# giri/whatsapp.py

import pywhatkit
import datetime
import re
from giri.utils import talk

def send_whatsapp(command):
    """Extracts phone number and message from voice command and sends a WhatsApp message."""
    try:
        # Regex to find a phone number (simple example, might need refinement for international numbers)
        # Looks for 10-15 digits, optionally starting with a plus sign
        phone_match = re.search(r'\+?\d{10,15}', command)
        if not phone_match:
            talk("Please provide a phone number in the command.")
            return

        number = phone_match.group(0)
        # Remove the phone number and "send whatsapp to" phrase from the command to get the message
        message = command.replace(phone_match.group(0), "").replace("send whatsapp to", "").strip()

        if not message:
            talk("Please provide a message to send.")
            return

        now = datetime.datetime.now()
        hour = now.hour
        minute = now.minute + 2  # sends after 2 minutes

        talk(f"Sending WhatsApp message to {number} with message: {message} 📱")
        pywhatkit.sendwhatmsg(number, message, hour, minute, wait_time=10)

    except Exception as e:
        talk(f"Something went wrong while sending the message: {e}")


