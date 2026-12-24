import time
import subprocess
import pyttsx3
import speech_recognition as sr
import eel
import webbrowser
import os
import re

from engein.config import ASSISTANT_NAME
from engein.db import (
    register_user as db_register_user,
    login_user as db_login_user,
    get_all_users as db_get_all_users,
    get_commands as db_get_commands,
    add_command as db_add_command,
    delete_command as db_delete_command
)

# Global voice settings
CURRENT_VOICE_INDEX = 2  # Default to Zira (Female)
CURRENT_VOICE_RATE = 175


def openUrl(url):
    try:
        eel.OpenUrl(url)()
    except Exception as e:
        print("Eel OpenUrl Error:", e)

    try:
        os.system(f'start "" "{url}"')
    except Exception as e:
        print("OS Open Error:", e)

    try:
        webbrowser.open(url, new=2)
    except Exception as e:
        print("Browser Error:", e)


def speak(text):
    """Speaks the text using pyttsx3 and displays it on UI"""
    global CURRENT_VOICE_INDEX, CURRENT_VOICE_RATE

    try:
        # Display message on Eel UI
        try:
            eel.DisplayMessage(text)()
        except Exception:
            pass

        engine = pyttsx3.init()
        voices = engine.getProperty('voices')

        if voices:
            idx = CURRENT_VOICE_INDEX if 0 <= CURRENT_VOICE_INDEX < len(voices) else 0
            engine.setProperty('voice', voices[idx].id)

        engine.setProperty('rate', CURRENT_VOICE_RATE)
        engine.say(text)
        engine.runAndWait()

    except Exception as e:
        print("Speak Error:", e)


@eel.expose
def takeCommand():
    """Captures microphone input and returns recognized text string"""
    r = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Listening...")
            try:
                eel.DisplayMessage("Listening...")()
            except Exception:
                pass

            r.pause_threshold = 1.0
            r.adjust_for_ambient_noise(source, duration=0.8)

            print("Please speak...")
            try:
                eel.DisplayMessage("Please speak...")()
            except Exception:
                pass

            audio = r.listen(
                source,
                timeout=7,
                phrase_time_limit=6
            )

        print("Recognizing...")
        try:
            eel.DisplayMessage("Recognizing...")()
        except Exception:
            pass

        query = r.recognize_google(
            audio,
            language='en-US'
        )

        print(f"User said: {query}")
        try:
            eel.DisplayMessage(f'"{query}"')()
        except Exception:
            pass

        return query.lower()

    except sr.WaitTimeoutError:
        print("Listening timeout")
        try:
            eel.DisplayMessage("I didn't hear anything.")()
        except Exception:
            pass
        return ""

    except sr.UnknownValueError:
        print("Could not understand audio")
        try:
            eel.DisplayMessage("Sorry, I could not understand.")()
        except Exception:
            pass
        return ""

    except sr.RequestError as e:
        print("Google Speech Recognition Error:", e)
        try:
            eel.DisplayMessage("Speech service unavailable.")()
        except Exception:
            pass
        return ""

    except Exception as e:
        print("takeCommand Error:", e)
        try:
            eel.DisplayMessage("Microphone error.")()
        except Exception:
            pass
        return ""


@eel.expose
def processCommand(query):
    """Processes both voice queries and text chat queries identically"""
    if not query or not query.strip():
        try:
            eel.ShowHood()()
        except Exception:
            pass
        return "Empty command"

    query = query.strip()
    print("Executing command:", query)

    try:
        eel.DisplayMessage(f'"{query}"')()
    except Exception:
        pass

    q_lower = query.lower()
    response = ""

    # 1. Greetings & Personal Identity
    if any(q_lower == g or q_lower.startswith(g + " ") for g in ["hello", "hi", "hey", "hola", "namaste"]):
        response = f"Hello! I am {ASSISTANT_NAME.capitalize()}. How can I assist you today?"
        speak(response)

    elif "who are you" in q_lower or "what is your name" in q_lower:
        response = f"I am {ASSISTANT_NAME.capitalize()}, your personal AI voice and desktop assistant."
        speak(response)

    elif "how are you" in q_lower:
        response = "I am operating at peak performance and ready to help you!"
        speak(response)

    elif "what can you do" in q_lower or q_lower == "help":
        response = "I can open applications, search Google, play YouTube videos, check the time and date, tell jokes, and save shortcuts!"
        speak(response)

    # 2. Time & Date
    elif "time" in q_lower and any(w in q_lower for w in ["what", "tell", "current", "time"]):
        from engein.features import get_time
        response = get_time()

    elif "date" in q_lower and any(w in q_lower for w in ["what", "today", "current", "date"]):
        from engein.features import get_date
        response = get_date()

    # 3. Jokes
    elif "joke" in q_lower:
        from engein.features import tell_joke
        response = tell_joke()

    # 4. YouTube
    elif "youtube" in q_lower or q_lower.startswith("play "):
        from engein.features import PlayYoutube
        response = PlayYoutube(query)

    # 5. Open commands
    elif "open" in q_lower:
        from engein.features import opencommand
        response = opencommand(query)

    # 6. Google Search
    elif "search" in q_lower or "google" in q_lower:
        from engein.features import search_google
        response = search_google(query)

    # 7. Fallback (search Google or execute directly)
    else:
        from engein.features import fallback_command
        response = fallback_command(query)

    # Make sure UI returns to original screen after processing
    time.sleep(1)
    try:
        eel.ShowHood()()
    except Exception:
        pass

    return response


@eel.expose
def allcommands():
    """Triggered by the microphone button: captures voice and executes command"""
    try:
        query = takeCommand()
        print("Mic captured query:", query)

        if not query:
            time.sleep(1)
            eel.ShowHood()()
            return ""

        return processCommand(query)

    except Exception as e:
        print("allcommands Error:", e)
        try:
            eel.DisplayMessage("Something went wrong.")()
            eel.ShowHood()()
        except Exception:
            pass
        return ""


# -------------------------------------------------------------
# User Authentication APIs (Exposed to Eel Frontend)
# -------------------------------------------------------------
@eel.expose
def register_user(name, email, password):
    """Registers user and saves email & password to SQLite3 maxxy.db"""
    return db_register_user(name, email, password)


@eel.expose
def login_user(email, password):
    """Logs in user and verifies/stores email & password in SQLite3 maxxy.db"""
    return db_login_user(email, password)


@eel.expose
def get_users_list():
    """Returns list of registered users"""
    return db_get_all_users()


# -------------------------------------------------------------
# Settings & Shortcuts APIs (Exposed to Eel Frontend)
# -------------------------------------------------------------
@eel.expose
def get_db_commands():
    """Returns all system and web shortcut commands from SQLite3"""
    return db_get_commands()


@eel.expose
def add_db_command(cmd_type, name, target):
    """Adds a new system or web shortcut command into SQLite3"""
    return db_add_command(cmd_type, name, target)


@eel.expose
def delete_db_command(cmd_type, cmd_id):
    """Deletes a shortcut command from SQLite3"""
    return db_delete_command(cmd_type, cmd_id)


@eel.expose
def get_voices():
    """Returns available pyttsx3 voices on the system"""
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        res = []
        for i, v in enumerate(voices):
            res.append({"id": i, "name": v.name})
        return res
    except Exception as e:
        return [{"id": 0, "name": f"Default Voice ({str(e)})"}]


@eel.expose
def set_voice_settings(voice_idx, rate):
    """Updates voice selection and speed rate"""
    global CURRENT_VOICE_INDEX, CURRENT_VOICE_RATE
    try:
        CURRENT_VOICE_INDEX = int(voice_idx)
        CURRENT_VOICE_RATE = int(rate)
        return {"status": "success", "message": "Voice settings updated!"}
    except Exception as e:
        return {"status": "error", "message": str(e)}


@eel.expose
def test_voice_sample(voice_idx, rate):
    """Speaks a quick test voice sample"""
    try:
        idx = int(voice_idx)
        rt = int(rate)
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        if voices and 0 <= idx < len(voices):
            engine.setProperty('voice', voices[idx].id)
        engine.setProperty('rate', rt)
        engine.say("Hello! This is your Maxxy voice test. How do I sound?")
        engine.runAndWait()
        return "Voice test completed successfully!"
    except Exception as e:
        return f"Voice test error: {str(e)}"
