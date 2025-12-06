# giri/memory.py

import os

MEMORY_FILE = "giri_memory.txt"

def remember(fact):
    with open(MEMORY_FILE, "w") as f:
        f.write(fact)

def recall():
    if not os.path.exists(MEMORY_FILE):
        return "I don’t remember anything yet."
    with open(MEMORY_FILE, "r") as f:
        return "You told me to remember: " + f.read()
