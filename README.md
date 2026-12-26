# Siri All-Mighty

A personal AI assistant for all your needs powered by **Groq** and **ElevenLabs**.

## **Siri** has two interfaces

### Textual App (siriApp.py)

- **Voice command** — This includes **Voice Activation** with the wakeword **"Alexa"**, and supports **Voice Input**.
- **Normal input** — This includes multiline prompts.

### Telegram bot (telebot.py)

- A **Multi-Step Tool-Calling** agent you can text or voice-message from your phone using **Telegram**.

A README is often the first item a visitor will see when visiting your repository. README files typically include information on:

## Why I made it

I was using [OpenClaw](https://openclaw.ai/) but kept running into API rate-limit errors, and **Siri** was getting on my nerves. I really wanted an AI Agent but my machine was too old. So, I made a lightweight AI agent for basic everyday tasks.

## What **Siri** does

- **Siri** can accept multiline prompts, as well as voice input using passive wakeword detection and one-time voice input.
- It uses **Groq's** `qwen/qwen3.8-27b` model to generate responses and reason (models like `openai/gpt-oss-120b` don't support parallel tool calling) while **ElevenLabs** is used for generating voice output.
- **Siri** supports **Wake Word** detection using `openwakeword`. It uses "Alexa" as the wakeword, which will be changed by "Siri" in the next build.
- **Siri** also supports *web search* including summarizing contents of a website using Exa from [**HackClub**](https://ai.hackclub.com/)
- It also supports **Multi-Step Tool-Calling** along with support for *elevated commands* like "sudo".
- Or you could use it from **Telegram**, which also accepts multiline prompts and voice input, but voice output won't be available.
- **Siri** can also play songs, if you would like. You can pause/play at your will.
- **Siri** uses `whisper-large-v3-turbo` for STT.

## Why **Siri** is useful

**Siri** is useful for people with old, or *not-so-good*, hardware. **Siri** is a *Lightweight AI Agent* which works even **PUT SOMETHING HERE**.

## How **Siri** works

- **Siri** works by using APIs provided by **Groq** and **ElevenLabs**. Groq is the *brain* of **Siri** and decides what to do with the prompt and uses the right tools when necessary. Whereas ElevenLabs is the *voice* of **Siri**.
- [`functions`](functions) folder contains functions which are required for **Siri** to function, like [`agent_call.py`](functions/agent_call.py). All functions are `python` programs.
- `tools` is a separate folder which contains all the tools that the agent uses, such as [`write_file.py`](tools/write_file.py),[`read_file.py`](tools/read_file.py).
- It also incorporates `SOUL.md` and `USER.md` which are in `.config` folder,to define Siri's soul and to store information about the user's characteristics for more personalised and consistent interactions along with **MEMORY.md** to store memories(There are hierarchies in memories but they are not useful yet).
- [`functions`](functions) folder also comes with MCP tools which can be used by other Apps like **ChatGPT** or **Claude**.
- There is a separate function for executing the tool-calls from **Groq**, called [`execute_tool_call.py`](functions/execute_tool_call.py)
- STT is done by the [`STT.py`](functions/STT.py) function, which uses `InputStream`, shared from [`wake.py`](functions/wake.py) in [`siriApp.py`](siriApp.py), to get input stream and `webrtcvad` for **Voice Activity Detection**.
- **Siri** initiates **wakeword** detection using `Voice Convo` button.
- For TUI, Siri uses `textual`, which gives **Siri** markdown support.

## Requirements

- `python "=3.12"`
- `zenity` for confirmation popups and password for *elevated commands*
- `yt-dlp` for downloading songs temporarily.
- `mpv` for playing songs.
- This project has only been tested on Arch Linux.
- **Groq** + **ElevenLabs** API keys (**Telegram** bot only needs **Groq**).
- **Telegram** bot token + your chat ID, for the Telegram bot, uses **BotFather**.

# SETUP

```bash
git clone https://github.com/BTG9161/SIri-All-Mighty.git
cd SIri-All-Mighty
uv sync
./install.sh
```

MAKE SURE TO RUN `./install.sh` FROM INSIDE the DIRECTORY provided in DIR.
`./install.sh` installs a global `restore` command for restoring sessions using `restore SESSION` and creates `.config` directory and initializes `USER.md` and `SOUL.md`. If you don't have `uv`, copy the dependencies from `pyproject.toml` into a `requirements.txt`, and then `pip install -r requirements.txt` instead.

## Create a `.env`

```.env
GROQ_API_KEY=your_key_here
ELEVENLABS_API_KEY=your_key_here
TELEGRAM_API_KEY=your_telegram_bot_token
PASS=secret_password
CHAT_IDS=comma,separated,allowed,chat,ids 
DIR=path/to/your/sandbox
```

- It is recommended that you set up your DIR as a sandbox by removing the comments in [`write_file.py`](tools/write_file.py) if you were to clone this repo, you could choose not to. Or set these as environment variables directly in your shell instead of using `.env`.
- `PASS` is the password for **Telegram** approving IDs authentication.

## Usage

### TUI

```bash
uv run siriApp.py
```

### Telegram Bot

```bash
uv run telebot.py
```

- Only chat IDs listed in `CHAT_IDS`, in `.env`(or environment vars), are allowed to talk to the bot.
- Or you can download the binaries from [Releases](https://github.com/BTG9161/SIri-All-Mighty/releases), and unzip them before executing.
- Don’t forget to make it executable `chmod +x siriApp`.

> **Security Warning:** Siri has access to elevated terminal commands and can run potentially dangerous and destructive commands, like `rm -rf /*`. Users are advised to run this agent in a sandboxed environment, whenever possible.

## Notes

- **Siri** also supports [**HackClub APIs**](https://ai.hackclub.com/keys/)
- `Siri.py` is not the main file — kept because... why not!?, no real use.
- You may change Siri.py for your system because I won't.
- `SETUP/` holds a helper script for finding your **Telegram** chat ID.
- Don't use it if you don't trust it, it has terminal access. Or you can remove it by running `rm functions/terminal_access.py` along with editing
`mcp_tools_creation.py` and `execute_tool_call.py`.
- The [Releases](https://github.com/BTG9161/SIri-All-Mighty/releases) may be outdated and may not reflect the current state of the project.

## Agent in Action

![alt text](images/image-5.png)
![alt text](images/image-4.png)
![alt text](images/image-1.png)
![alt text](images/image-2.png)

## Prev Build

- The previous build is a simple terminal script.
- The previous build includes voice output, which is also present in this build, it is in the [Releases](https://github.com/BTG9161/SIri-All-Mighty/releases) page, but the prev build doesn't have a UI.
- Siri2-macOS.zip and telebot-macOS.zip are the builds.

![alt text](images/image-3.png)
