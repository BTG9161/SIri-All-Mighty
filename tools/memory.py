import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
DIR = os.getenv("DIR")

memory_file = Path(DIR, "MEMORY.md").resolve()

def memory(memory_piece: str, importance: int) -> str:
    """To store a piece of memory.
    
    ARGS:
        memory_piece: Piece of memory that needs to be stored. It should be single line.
        importance: How important is the piece of memory, in a scale of 1 to 10.
    
    NOTE: While creating a memory keep in mind that the memory should be in third person perspective, and not in first person."""
    global memory_file

    try:
        if not memory_file.exists(): # Create the file  if doesn't exist.
            memory_file.write_text("# Memories", encoding="utf-8")
        
        with memory_file.open('r', encoding="utf-8") as f:
            memories = f.read()
            if not "# MEMORIES" in memories: # Make the heading if not there, like deleted all the text.
                with memory_file.open('w', encoding="utf-8") as file:
                    file.write("# MEMORIES \n")
        
        with memory_file.open('a', encoding="utf-8") as file:
            file.write(f"\n- {memory_piece}, Importance: {importance}\n")

        return f"Memory stored: {memory_piece} with importance {importance}."

    except Exception as e:
        return f"Error storing memory: {e}"


def memory_access() -> str:
    """To access stored memories."""
    global memory_file

    if not memory_file.exists():
        return ""
    
    with memory_file.open('r', encoding="utf-8") as file:
        return file.read()

def delete_memory(key_words: list) -> str:
    """To delete a specific memory.
    
    ARGS:
        key_words: A list containing keywords pertaining the memory piece."""
    with memory_file.open('r', encoding="utf-8") as f:
        lines = f.readlines()

    deleted = []
    result  = ""
    for i, line in enumerate(lines):
        if any(word.lower() in line.lower() for word in key_words):
            result +=  f"Match found at line {i+1}: {line.strip()}"

            deleted.append(i+1)
            deleted.append(i)

    if not deleted:
        return "Nothing to delete. Now keywords match."
    
    newlines = [
        line for i, line in enumerate(lines) if i not in deleted
    ]

    with memory_file.open('w', encoding="utf-8") as f:
        f.writelines(newlines)
    
    return result


if __name__=="__main__":
    x = delete_memory(["list"])
    print(x)


