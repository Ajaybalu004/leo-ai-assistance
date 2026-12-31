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

recognizer = sr.Recognizer()
recognizer.pause_threshold = 0.8

microphone = sr.Microphone()

with microphone as source:
    print("Calibrating microphone...")
    recognizer.adjust_for_ambient_noise(source, duration=1)


def listen():
    with microphone as source:
        print("Listening...")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(
            audio,
            language="en-IN"
        )

        print("You:", text)
        return text.lower()

    except sr.UnknownValueError:
        print("Leo couldn't understand your voice.")
        return ""

    except sr.RequestError as e:
        print("Speech recognition error:", e)
        return ""

sites = {
    "youtube": "https://youtube.com",
    "google": "https://google.com",
    "github": "https://github.com",
    "linkedin": "https://linkedin.com",
}

while True:
    command = listen()

    if command == "":
        continue

    wake_words = ["leo","leon", "helio"]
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

    if command == "exit":
        speak("Goodbye, Ajay.")
        break

    elif command.startswith("open "):
        website = command.replace("open ", "", 1).strip()

        if website in sites:
            speak(f"Opening {website}.")
            webbrowser.open(sites[website])
        else:
            speak("Sorry, I don't know that website.")

