import pyttsx3
import webbrowser
import time
from datetime import datetime
import speech_recognition as sr
from google import genai

client =genai.Client()

engine = pyttsx3.init()

def speak(text):
    print("Leo:",text)
    engine.say(text)
    engine.runAndWait()


speak("Nice to meet you, Ajay.")

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        recognizer.pause_threshold = 0.8  # wait before stopping
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("Listening...")  # speak only after this
        audio = recognizer.listen(source)
        print("Recorded. Level:", round(recognizer.energy_threshold))
    try:
        text = recognizer.recognize_google(audio, language="en-IN")
        print("You:",text)
        return text.lower()
    except sr.UnknownValueError:
        print("Heard sound, but no clear words.")  # tells you what happened
        return ""  # listen again
    except sr.RequestError as e:
        print("Error:", e)
        # speak("I can't reach the internet.")
        return ""

last_id = None

def listen():
    recognizer = sr.Recognizer()
    recognizer.energy_threshold = 150
    recognizer.dynamic_energy_threshold = False
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio, language="en-IN")
        print("You:", text)
        return text.lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError as e:
        print("Error:", e)
        return ""

sites = {
    "youtube": "https://youtube.com",
    "google": "https://google.com",
    "github": "https://github.com",
    "linkedin": "https://linkedin.com",
}

while True:
    command = listen()
    # command = input("Type a command: ").lower()

    wake_words = ["leo", "helio"]
    words = command.split()

    if not any(word in words for word in wake_words):
        continue

    words = [w for w in words if w not in wake_words + ["hey"]]
    command = " ".join(words)

    if command == "":
        speak("Yes, Ajay?")
        command = listen()

    if command == "":
        continue

