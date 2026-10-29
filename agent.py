import os
import pyttsx3
import speech_recognition as sr
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", ""))

engine = pyttsx3.init()
engine.setProperty("rate", 165)


def speak(text: str):
    engine.say(text)
    engine.runAndWait()


def ask_openai(prompt: str) -> str:
    if not os.getenv("OPENAI_API_KEY"):
        return "OpenAI API key is not configured. Please set OPENAI_API_KEY."
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are JARVIS, a helpful AI assistant. Be concise, polished, and confident."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.5,
        )
        return response.choices[0].message.content.strip()
    except Exception as exc:
        return f"AI error: {exc}"


def listen_for_command() -> str:
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()

    with microphone as source:
        print("Speak your command...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source, timeout=10, phrase_time_limit=10)

    try:
        text = recognizer.recognize_google(audio)
        return text
    except Exception:
        return ""


def listen_for_wake_word() -> str:
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()

    with microphone as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Listening for wake word...")
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

    try:
        text = recognizer.recognize_google(audio)
        return text.lower()
    except Exception:
        return ""


def jarvis_cycle():
    while True:
        wake_text = listen_for_wake_word()
        if "jarvis" in wake_text or "hey jarvis" in wake_text:
            print("Wake word detected.")
            command = listen_for_command()
            if not command:
                speak("I did not catch that. Please say it again.")
                continue

            reply = ask_openai(command)
            print(f"Assistant reply: {reply}")
            speak(reply)
