# Siri All-Mighty
A personal DIY assistant for all your needs, powered by **Groq** and **ElevenLabs**.

## The project has two interfaces in the current version:
### With TUI:
**siriApp.py**:
- **Voice command** — This includes **Voice Activation** with the wakeword **"Alexa"**, and supports **Voice Input**.
- **Normal input** — This includes multiline prompts.

**Telegram bot** (telebot.py):
- A tool-calling agent you can text or voice-message from your phone using **Telegram**.

## Terminal based(Older build):
- This is the older version of Siri All-Mighty which doesn't include any UI, just simple terminal.
- The version of the build is 1.1.0, you can find the source code, or the zip file in releases. 
- Voice assistant (Siri2.py) — the original, mic + keyboard input, spoken replies, also includes multiline prompts.

## What it does
- Siri can accept text with multiline prompts and also has the ability to respond in **Markdown**. Siri uses **Groq's** `qwen/qwen3.8-27b` model to generate responses and reason (models like `openai/gpt-oss-120b` don't support parallel tool calling) while **ElevenLabs** is used for generating voice output.
- Siri supports **Wake Word** detection using `openwakeword`. It uses "Alexa" as the wake word which will be changed by "Siri" in the next build.
- It also supports **Multi-Step Tool-Calling** along with support for *elevated commands* like "sudo".
- Or you could use it from **Telegram** which also accepts multiline prompts and voice input, but voice output won't be available.
- Siri can also play songs, if you would like. You can pause/play at your will.
- Siri uses `whisper-large-v3-turbo` for STT.

## How it works
- Siri works by using APIs provided by Groq and ElevenLabs. Groq is the *brain* of Siri and decides what to do with the prompt and uses the right tools when necessary.
- `functions` folder contains files, sometimes multiple functions in one file due to their similarity, which are all python programs. Siri comes with predefined functions, you can choose to edit those if you clone this repo.
- `tools` is a separate folder which contains all the tools the agent uses.
- It also incorporates `SOUL.md` and `USER.md` which are in `.config` folder,to define Siri's soul and to store information about the user's characteristics for more personalised and consistent interactions along with **MEMORY.md** to store memories(There are hierarchies in memories but they are not useful yet).
- `functions` folder also comes with MCP tools which can be used by other Apps like **ChatGPT** or **Claude**.
- Functions in the folder are not limited to tools and also contain helper functions like STT among other things.
- There is a separate function for executing the tool-calls from **Groq**.
- STT is done by the `STT.py` function which uses `InputStream`, shared from `wake.py` in `siriApp.py`, to get input stream and `webrtcvad` for **Voice Activity Detection**.
- Siri initiates **wakeword** detection using `Voice Convo`.
- For TUI, Siri uses `textual`, which gives Siri markdown support.

## Requirements
- `python>=3.12`
- `zenity` for confirmation popups and password for *elevated commands*
- `yt-dlp` for downloading songs temporarily.
- `mpv` for playing songs.
- This project has only been tested on Arch Linux.
- **Groq** + **ElevenLabs** API keys (**Telegram** bot only needs **Groq**).
- **Telegram** bot token + your chat ID, for the Telegram bot, uses **BotFather**.

# SETUP
```
git clone https://github.com/BTG9161/SIri-All-Mighty.git
cd SIri-All-Mighty
uv sync
./install.sh
```
MAKE SURE TO RUN `./install.sh` FROM INSIDE the DIRECTORY provided in DIR.
`./install.sh` installs a global `restore` command for restoring sessions using `restore SESSION` and creates `.config` directory and initializes `USER.md` and `SOUL.md`. If you don't have `uv`, copy the dependencies from `pyproject.toml` into a `requirements.txt`, and then `pip install -r requirements.txt instead`.

Create a `.env`:
```
GROQ_API_KEY=your_key_here
ELEVENLABS_API_KEY=your_key_here
TELEGRAM_API_KEY=your_telegram_bot_token
PASS=secret_password
CHAT_IDS=comma,separated,allowed,chat,ids 
DIR=path/to/your/sandbox
```
- It is recommended that you set up your DIR as a sandbox, you could choose not to. Or set these as environment variables directly in your shell instead of using `.env`.
- `PASS` is the password for **Telegram** approving IDs authentication.

## Usage
### TUI:
```
uv run siriApp.py
```
### Telegram Bot: 
```
uv run telebot.py
```
- Only chat IDs listed in `CHAT_IDS`, in `.env`(or environment vars), are allowed to talk to the bot.
- Or you can download the binaries from releases, and unzip them before executing.
- Don’t forget to make it executable `chmod +x siriApp`.

> **Security Warning:** Siri has access to elevated terminal commands and can run potentially dangerous and destructive commands, like `rm -rf /*`. Users are advised to run this agent in a sandboxed environment, whenever possible.

## Notes:
- `Siri.py` is not the main file — kept because...why not!?, no real use.
- You may change Siri.py for your system, because I won't.
- `SETUP/` holds a helper script for finding your **Telegram** chat ID.
- Don't use it if you don't trust it, it has terminal access. Or you can remove it by running `rm functions/terminal_access.py` along with editing
`mcp_tools_creation.py` and `execute_tool_call.py`.
- The releases may be outdated and may not reflect the current state of the project.

## Agent in Action
![alt text](images/image-5.png)
![alt text](images/image-4.png)
![alt text](images/image-1.png)
![alt text](images/image-2.png)

## Prev Build
- The previous build includes voice output, which is also present in this build, is in the releases page, but the prev build doesn't have a UI.
- Siri2-macOS.zip and telebot-macOS.zip are the builds.

![alt text](images/image-3.png)
