import os
import time
import datetime
import win32com.client
import platform
import psutil
import socket
import uuid

#functions which define several tools used by ruby to assist me in my daily tasks.

#function for ruby's speech
def ruby_speak(text, pause=0):
    speaker = win32com.client.Dispatch("SAPI.SpVoice")
    speaker.Rate = 1
    segments = text.split('|')
    for segment in segments:
        cleaned = segment.strip()
        if cleaned:
            speaker.Speak(cleaned)
            time.sleep(pause)

#function for ruby to take notes
def take_note():
    #block to check if user wants to start new session, if yes naming the new txt file
    ruby_speak("Do you want to start a new session?")
    session = input("Y/N: ").lower().strip()
    if session == 'y': 
        ruby_speak("Starting new session.")
        filepath = input("file name: ")
        filepath = filepath + ".txt"
    if session == 'n':
        ruby_speak("Continuing in existing session.")
        filepath = ("notes.txt")

    #the line to add date and time to each note which is added to the txt file
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    ruby_speak("What should I write?")
    
    #actual code to take notes for ruby
    note = input("Note: ")
    note = f"\n{'-'*40}\n[{timestamp}]\n{note.strip()}\n"

    with open(filepath, "a", encoding="utf-8") as f:
        f.write(note)
        ruby_speak("Note saved.")

#function for ruby to open apps for me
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

#function for ruby to get time and tell me the time when i ask
def get_time():
    now = datetime.datetime.now().strftime("%I:%M %p")
    ruby_speak(f"the time is {now}.")

#function for ruby to clear the notes.txt file present where she takes notes for me
def clear_notes():
    try:
        open("notes.txt", "w").close()
        ruby_speak("All notes have been cleared.")
    except Exception:
        ruby_speak("I couldn't clear the note.")

#function for ruby to start a countdown of my choice of time
def countdown(duration):
    try: 
        duration = duration.strip().lower()

        if "minute" in duration:
            number = float(duration.split()[0])
            seconds = int(number * 60)
        else:
            seconds = int(duration)
        
        ruby_speak(f"Starting countdown for {seconds} seconds now.")
        
        while seconds > 0:
            print (seconds)
            ruby_speak(str(seconds))
            time.sleep(1)
            seconds -= 1
        
        print("Time's up!")
        ruby_speak("Time's up!")
    except ValueError:
        ruby_speak("Please enter a valid number.")

#function for ruby to open the projects folder
def open_folder():
    ruby_speak("what folder should I open")
    folder = input("Folder: ")
    ruby_speak("Opening your folder.")
    os.startfile(rf"C:\Users\Gulgul\Desktop\{folder}")

def del_files():
    ruby_speak("What files do you want me to delete")

    file = input("file name: ")
    file = file + ".txt"
    ruby_speak("Are you sure you want to delete this file?")
    resp = input("Y/N: ").lower().strip()
    if resp == 'y':
        os.remove(rf"C:\Users\Gulgul\Desktop\ruby_assistant\{file}")
        ruby_speak("The said file has been deleted.")
    elif resp == 'n':
        ruby_speak("Ok I won't delete any files.")

def get_system_info():
    info = {}
    #OS details
    info["OS"] = platform.system()
    info["OS Version"] = platform.version()
    info["Release"] = platform.release()
    info["Machine"] = platform.machine()

    #CPU + RAM Info
    info["CPU"] = platform.processor()
    info["Cores"] = psutil.cpu_count(logical=True)
    info["CPU Usage %"] = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory()
    info["RAM Total (GB)"] = round(mem.total / (1024**3), 2)
    info["RAM Used (GB)"] = round(mem.used / (1024**3), 2)

    #Disk info
    disk = psutil.disk_usage('/')
    info["Disk Total (GB)"] = round(disk.total / (1024**3), 2)
    info["Disk Free (GB)"] = round(disk.free / (1024**3), 2)

    #Network info
    info["Hostname"] = socket.gethostname()
    info["Local IP"] = socket.gethostbyname(socket.gethostname())
    #info["MAC Address"] = ':'.join(['{:0.2x}'.format((uuid.getnode() >> i) & 0xff)for i in range(0, 48, 8)][::-1])
    
    #Battery info
    if hasattr(psutil, "sensors_battery"):
        battery = psutil.sensors_battery()
        if battery:
            info["Battery%"] = battery.percent

    return info

