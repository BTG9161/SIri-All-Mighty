import os
from pathlib import Path
from dotenv import load_dotenv
from tools.memory import memory_access

load_dotenv()
DIR = os.getenv("DIR")

if os.path.exists(".config"):
    if not os.path.exists(".config/SOUL.md"):
        with open(".config/SOUL.md", 'w'):
            pass
    if not os.path.exists(".config/USER.md"):
        with open(".config/USER.md", 'w'):
            pass
else:
    os.makedirs(".config", exist_ok=True)
    if not os.path.exists(".config/SOUL.md"):
        with open(".config/SOUL.md", 'w'):
            pass
    if not os.path.exists(".config/USER.md"):
        with open(".config/USER.md", 'w'):
            pass

files = [".config/SOUL.md", ".config/USER.md", "system_prompt.txt"]
parts = []

def build_system_prompt():
    for file in files:
        path_to_file = Path(DIR, file).resolve()
        parts.append(path_to_file.read_text(encoding="utf-8"))

    memories = memory_access()
    if memories:
        parts.append("Long-term memories: \n" + memories)

    return "\n\n".join(parts)

