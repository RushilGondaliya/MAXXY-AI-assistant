import os
import subprocess
import webbrowser
import re
import datetime
import random
import urllib.parse
import sqlite3

try:
    import pywhatkit as kit
except Exception as e:
    kit = None
    print("PyWhatKit import warning:", e)

from engein.config import ASSISTANT_NAME

DB_NAME = "maxxy.db"


def speak_through_command(text):
    """Dynamically import speak to prevent circular dependency"""
    try:
        from engein.command import speak
        speak(text)
    except Exception as e:
        print("Features Speak Error:", e)


def get_db_connection():
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def opencommand(query):
    """Opens system applications or web URLs based on voice/text command"""
    original_query = query
    # Clean query
    clean_query = query.lower()
    clean_query = clean_query.replace(ASSISTANT_NAME.lower(), "")
    clean_query = clean_query.replace("open", "").strip()

    if not clean_query:
        speak_through_command("What would you like me to open?")
        return "What would you like me to open?"

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        # 1. Search in sys_commands
        cursor.execute("SELECT name, path FROM sys_commands WHERE LOWER(name) = ?", (clean_query,))
        sys_res = cursor.fetchone()
        if sys_res:
            name, path = sys_res["name"], sys_res["path"]
            speak_through_command(f"Opening {name}")
            try:
                os.startfile(path)
            except Exception:
                subprocess.Popen(path, shell=True)
            return f"Opening {name}"

        # 2. Search in web_commands
        cursor.execute("SELECT name, url FROM web_commands WHERE LOWER(name) = ?", (clean_query,))
        web_res = cursor.fetchone()
        if web_res:
            name, url = web_res["name"], web_res["url"]
            speak_through_command(f"Opening {name}")
            webbrowser.open(url)
            return f"Opening {name}"

        # 3. Known built-in Windows applications
        builtins = {
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "calc": "calc.exe",
            "paint": "mspaint.exe",
            "mspaint": "mspaint.exe",
            "cmd": "cmd.exe",
            "command prompt": "cmd.exe",
            "terminal": "wt.exe",
            "explorer": "explorer.exe",
            "file explorer": "explorer.exe",
            "task manager": "taskmgr.exe",
            "camera": "start microsoft.windows.camera:",
            "settings": "start ms-settings:",
            "chrome": "start chrome",
            "google chrome": "start chrome",
            "edge": "start msedge",
            "microsoft edge": "start msedge",
            "vs code": "code",
            "vscode": "code"
        }

        if clean_query in builtins:
            cmd = builtins[clean_query]
            speak_through_command(f"Opening {clean_query}")
            if cmd.startswith("start "):
                os.system(cmd)
            else:
                subprocess.Popen(cmd, shell=True)
            return f"Opening {clean_query}"

        # 4. Known Web domains or direct URLs
        web_shortcuts = {
            "youtube": "https://www.youtube.com",
            "google": "https://www.google.com",
            "gmail": "https://mail.google.com",
            "github": "https://github.com",
            "facebook": "https://www.facebook.com",
            "instagram": "https://www.instagram.com",
            "twitter": "https://www.twitter.com",
            "chatgpt": "https://chat.openai.com",
            "wikipedia": "https://www.wikipedia.org",
            "canva": "https://www.canva.com",
            "whatsapp": "https://web.whatsapp.com",
            "spotify": "https://open.spotify.com"
        }

        if clean_query in web_shortcuts:
            url = web_shortcuts[clean_query]
            speak_through_command(f"Opening {clean_query}")
            webbrowser.open(url)
            return f"Opening {clean_query}"

        # If it looks like a web address (e.g., example.com)
        if "." in clean_query and " " not in clean_query:
            target_url = clean_query if clean_query.startswith("http") else f"https://{clean_query}"
            speak_through_command(f"Opening {clean_query}")
            webbrowser.open(target_url)
            return f"Opening {clean_query}"

        # 5. Try system launch or search
        try:
            speak_through_command(f"Trying to open {clean_query}")
            os.system(f'start "" "{clean_query}"')
            return f"Opening {clean_query}"
        except Exception:
            # Fallback to web search
            url = f"https://www.google.com/search?q={urllib.parse.quote(clean_query)}"
            webbrowser.open(url)
            speak_through_command(f"Could not find local app. Searching Google for {clean_query}")
            return f"Searching Google for {clean_query}"

    except Exception as e:
        msg = f"Sorry, could not open {clean_query}: {str(e)}"
        print(msg)
        speak_through_command("Sorry, something went wrong while opening that.")
        return msg
    finally:
        conn.close()


def PlayYoutube(query):
    """Extracts song/video title and plays on YouTube"""
    search_term = extract_yt_term(query)
    print("YouTube search query:", search_term)

    if not search_term:
        speak_through_command("What would you like me to play on YouTube?")
        return "What would you like me to play on YouTube?"

    speak_through_command(f"Playing {search_term} on YouTube")

    played = False
    if kit:
        try:
            kit.playonyt(search_term)
            played = True
        except Exception as e:
            print("pywhatkit playonyt error, falling back to browser:", e)

    if not played:
        yt_url = f"https://www.youtube.com/results?search_query={urllib.parse.quote(search_term)}"
        webbrowser.open(yt_url)

    return f"Playing '{search_term}' on YouTube"


def extract_yt_term(command):
    cmd = command.lower()
    # Remove phrases like "play ... on youtube", "on youtube", "play", "youtube"
    cmd = re.sub(r'\bplay\s+', '', cmd)
    cmd = re.sub(r'\s+on\s+youtube\b', '', cmd)
    cmd = re.sub(r'\s+in\s+youtube\b', '', cmd)
    cmd = re.sub(r'\byoutube\b', '', cmd)
    return cmd.strip()


def get_time():
    now = datetime.datetime.now()
    time_str = now.strftime("%I:%M %p")
    response = f"The current time is {time_str}"
    speak_through_command(response)
    return response


def get_date():
    now = datetime.datetime.now()
    date_str = now.strftime("%A, %B %d, %Y")
    response = f"Today is {date_str}"
    speak_through_command(response)
    return response


def tell_joke():
    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "Why did the computer keep freezing? Because it left its Windows open!",
        "There are only 10 types of people in the world: those who understand binary, and those who don't.",
        "Why was the JavaScript developer sad? Because he didn't know how to 'null' his feelings.",
        "Artificial intelligence is no match for natural stupidity!",
        "Why do Java programmers wear glasses? Because they don't C#!"
    ]
    joke = random.choice(jokes)
    speak_through_command(joke)
    return joke


def search_google(query):
    clean = re.sub(r'^(search for|search|google)\s+', '', query, flags=re.IGNORECASE).strip()
    if not clean:
        clean = query
    speak_through_command(f"Searching Google for {clean}")
    webbrowser.open(f"https://www.google.com/search?q={urllib.parse.quote(clean)}")
    return f"Searching Google for '{clean}'"


def fallback_command(query):
    # Check if query is short greeting or gratitude
    q_low = query.lower()
    if any(thanks in q_low for thanks in ["thank you", "thanks", "dhanyawad", "shukriya"]):
        resp = "You're very welcome! I'm always happy to help."
        speak_through_command(resp)
        return resp
    elif any(bye in q_low for bye in ["bye", "goodbye", "exit", "quit"]):
        resp = "Goodbye! Have a wonderful day!"
        speak_through_command(resp)
        return resp

    # Check if it's an app name without the word "open"
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT name, url FROM web_commands WHERE LOWER(name) = ?", (q_low,))
    web_res = cursor.fetchone()
    if web_res:
        conn.close()
        return opencommand(f"open {query}")

    cursor.execute("SELECT name, path FROM sys_commands WHERE LOWER(name) = ?", (q_low,))
    sys_res = cursor.fetchone()
    conn.close()
    if sys_res:
        return opencommand(f"open {query}")

    # Fallback to searching Google
    return search_google(query)
