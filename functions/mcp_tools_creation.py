# Run this whenever a new tool is created, along with updating execute_tool_call if the function name is changed.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import json 
from tools.memory import memory, delete_memory
from tools.player import Player
from tools.read_file import read_file
from tools.write_file import write_file
from tools.delete_file import delete_file
from mcp.server.fastmcp import FastMCP
from tools.terminal_access import TerminalAccess
from tools.web_search import Exa_HackClub


mcp = FastMCP("terminal")
terminal = TerminalAccess()
player = Player()
Exa = Exa_HackClub()

mcp.tool()(delete_file)
mcp.tool()(write_file)
mcp.tool()(terminal.run_command)
mcp.tool()(memory)
mcp.tool()(read_file)
mcp.tool()(player.play)
mcp.tool()(Exa.ask_web)
mcp.tool()(Exa.web_contents)
mcp.tool()(delete_memory)

tools = []
tools_string = ""
for tool in mcp._tool_manager.list_tools():
    tools.append({
        "type": "function",
        "function": {
            "name": tool.name,
            "description": tool.description,
            "parameters": tool.parameters
        }
    })

BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR/"mcp_server_json_tool.json", 'w') as f:
    json.dump(tools, f, indent=2)


if __name__=="__main__":
    mcp.run(transport="stdio")