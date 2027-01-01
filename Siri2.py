import os
import sys
import json

from datetime import datetime
from tools.sessions import store_session
from functions.agent_loop import agent_loop
from functions.special_prompts import build_system_prompt


prompt_list = []

USER_MEMORY_FILE = "current_session.json"


def _resource_path(relative_path):
    base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)


print("Chatting benings...")
class handle_prompt():
    def __init__(self, prompt):
        self.prompt = prompt
        self.response = None
        self.terminal = []
        self.tool_calls = None
        self.process_prompt()

    def process_prompt(self):        
        if not self.prompt.strip():
            return 
        
        # Verbose flag (only works if script called with specific CLI args)
        verbose=False
        if len(sys.argv)==3 and (sys.argv[2]=="-v" or sys.argv[2]=="--verbose"):
            verbose=True

        # Special command to delete memory file
        if self.prompt.lower() == "delete" and os.path.exists(USER_MEMORY_FILE):
            os.remove(USER_MEMORY_FILE)
            print("Memory file deleted!")
            return

        # Load existing conversation memory if it exists
        if os.path.exists(USER_MEMORY_FILE):
            with open(USER_MEMORY_FILE, "r") as f:
                user_messages = json.load(f)

        else:
            # First run: define system prompts
            system_prompt = build_system_prompt()

            # Initialize conversation with system prompt
            user_messages = [
            {"role": "system", "content": system_prompt},
            ]
        
        user_messages.append({
            "role": "user",
            "content": self.prompt,
            "timestamp": datetime.now().astimezone().isoformat(timespec="seconds")
            })
        with open(USER_MEMORY_FILE, "w") as f:
                json.dump(user_messages, f, indent=2)
        
        agent_loop(self, user_messages)
        
        # Exit condition
        if 'bye' in self.prompt.lower():
            if os.path.exists("SessionContext.pkl"):
                os.remove("SessionContext.pkl")
            store_session(USER_MEMORY_FILE)

        

"""
    # Print reply and play audio
    print("bot> " + reply + "\n")
    subprocess.Popen(["afplay", "output.mp3"])

    # Verbose logging (tokens, etc.)
    if verbose:
        print(f"User prompt: {prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
"""

