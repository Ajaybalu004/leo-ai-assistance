import pyttsx3
import webbrowser
from datetime import datetime
import speech_recognition as sr

engine = pyttsx3.init()

def speak(text):
    print("Leo:",text)
    engine.say(text)
    engine.runAndWait()

speak("Nice to meet you, Ajay.")

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source,duration=1)
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        print("You:",text)
        return text.lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError as e:
        print("Error:", e)
        # speak("I can't reach the internet.")
        return ""


while True:
    command = listen()

    if "leo" not in command:
        continue

    if command == "leo":
        speak("Yes, Ajay?")
        command = listen()

    if "time" in command.split():
        speak(datetime.now().strftime("It is %I:%M %p"))
    elif "youtube" in command:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube.")
    elif "google" in command:
        webbrowser.open("https://google.com")
        speak("Opening Google.")
    elif "bye" in command:
        speak("Goodbye.")
        break
    else:
        speak("I don't know that yet.")

