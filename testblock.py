import os
import time
import datetime
import win32com.client
#blocks of code used for checking control flow and proper functioning of code, helps in localising problem since these blocks of code give a known response
#function for ruby's speech
def ruby_speak(text, pause=0.5):
    speaker = win32com.client.Dispatch("SAPI.SpVoice")
    speaker.Rate = 0
    segments = text.split('|')
    for segment in segments:
        cleaned = segment.strip()
        if cleaned:
            speaker.Speak(cleaned)
            time.sleep(pause)

#function for ruby to get time and tell me the time when i ask
def get_time():
    now = datetime.datetime.now().strftime("%I:%M %p")
    ruby_speak(f"the time is {now}.")


#the actual test block for ruby

def open_app(app_name):
    if "spotify" in app_name:
        ruby_speak("opening spotify")
        os.startfile("spotify")
    elif "notepad" in app_name:
        ruby_speak("opening notepad")
        os.system("notepad")
    elif "chrome" in app_name:
        ruby_speak("opening chrome")
        os.startfile("chrome")
    elif "brave" in app_name:
        ruby_speak("opening brave")
        os.startfile("brave")
    elif "calc" in app_name:
        ruby_speak("opening calculator")
        os.system("calc")
    else:
        ruby_speak("Sorry, i don't know that app yet")


ruby_speak("how do i help you?")

while True:
    command = input("You: ").lower()

    if any (kw in command for kw in ["start", "launch", "open", "startup"]):
        ruby_speak("What app would you like for me to open for you?")
        app = input("App: ")
        open_app(app)
    
    elif 'time' in command:
        get_time()

    elif 'exit' in command or 'quit' in command:
        ruby_speak("Goodbye.")
        break
    else: 
        ruby_speak("Sorry, I didnt understand that.")