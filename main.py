import sys
import os

from giri.wakeword import listen_for_wakeword
from giri.core import run_giri
from giri.utils import talk


def main():
    talk("Hello, I am Google. How can I help you today?")
    while True:
        if listen_for_wakeword():
            run_giri()

if __name__ == "__main__":
    main()


