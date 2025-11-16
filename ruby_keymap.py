
import re
from llm_client import query_llama

#map keywords/phrases to functions or tools
keyword_map = {
     "take_note": [
        "take a note", "make a note", "note down",
        "write down", "remember this", "jot this down"
    ],
    "clear_notes": [
        "clear notes", "delete notes", "erase notes",
        "remove all notes", "reset notes"
    ],
    "open_app": [
        "open app", "launch app", "start app",
        "run app", "execute app"
    ],
    "get_time": [
        "what time is it", "current time", "tell me the time"
    ],
    "countdown": [
        "set timer", "start timer", "countdown", "start countdown"
    ],
    "open_folder": [
        "open folder", "show folder", "explore folder",
        "open directory", "explore directory"
    ],
    "del_files": [
        "delete file", "remove file", "erase file"
    ],
    "get_system_info": [
        "system info", "device info", "system status", "computer info"
    ]
}

def match_command(user_input, use_llama = True):

    #lowercase and strip whitespaces
    user_input = user_input.lower().strip()
    
    #replace white spaces with single space
    user_input = re.sub(r"\s+", " ", user_input)

    for cmd_name, triggers in keyword_map.items():
        for phrase in sorted(triggers, key=len, reverse=True):
            if f" {phrase} " in f" {user_input} ":
                return cmd_name
            
    #fallback to llama for unknown command
    if use_llama:
        prompt = f"""
        You are a command classifier for a virtual assistant.
        User says: "{user_input}"
        Match it to one of these commands: {list(keyword_map.keys())}.
        Respond with only the command key (e.g., 'get_time') or 'unknown'.
        """
        if use_llama:
            llama_response = query_llama(prompt).strip().lower()
            print(f"[DEBUG] LLaMA response raw: {llama_response}")  # see exactly what LLaMA returned
            llama_response = llama_response.replace(" ", "_").replace("-", "_")
            print(f"[DEBUG] LLaMA response normalized: {llama_response}")
        if llama_response in keyword_map:
            return llama_response
        
    #extra check for substring
    for key in keyword_map:
        if key.replace("_", " ") in user_input:
            return key
        

    return None