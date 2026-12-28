import os
import time

from dotenv import load_dotenv
from functions.tool import tools
from openrouter import OpenRouter
from openrouter.errors import TooManyRequestsResponseError
from groq import Groq, RateLimitError, APIConnectionError

load_dotenv()
HACK_CLUB_API_KEY = os.getenv("HACK_CLUB_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)

hackclub_client = OpenRouter(
    api_key=HACK_CLUB_API_KEY,
    server_url="https://ai.hackclub.com/proxy/v1",
)

def agent_call(messages):
    max_attempts = 5
    for attempt in range(max_attempts): # attempt = 0, 1, 2,...
        try:
            response = client.chat.completions.create(
                model="qwen/qwen3.8-27b",
                messages=messages,
                tools=tools,
                temperature=0.3,  # Keep temperature between 0.0 - 0.5 for best tool calling results
                tool_choice="auto",
                max_completion_tokens=4096,
            )
            return response
        
        except RateLimitError as e:
            if attempt == max_attempts - 1:
                def hackclub_agent_call(messages):
                    max_attempts = 5
                    for attempt in range(max_attempts):
                        try:
                            response = hackclub_client.chat.send(
                                model="qwen/qwen3.8-27b",
                                messages=messages,
                                tools=tools,
                                temperature=0.3,
                                tool_choice="auto",
                                max_completion_tokens=4096,
                            )
                            return response
                        except TooManyRequestsResponseError as e:
                            if attempt == max_attempts - 1:
                                raise
                            wait = getattr(e, "retry_after", None) or 15
                            print(f"Rate Limit Error, retrying in {wait}s (attempt {attempt+1} / {max_attempts})")
                            time.sleep(wait)
                
                return hackclub_agent_call(messages)
            
            wait = getattr(e, "retry_after", None) or 15
            print(f"Rate Limit Error, retrying in {wait}s (attempt {attempt+1} / {max_attempts})")
            time.sleep(wait)

            
            return hackclub_agent_call(messages)

        except APIConnectionError:
            return "APIError"

        except Exception as e:
            def hackclub_agent_call(messages):
                max_attempts = 5
                for attempt in range(max_attempts):
                    try:
                        response = hackclub_client.chat.send(
                            model="qwen/qwen3.8-27b",
                            messages=messages,
                            tools=tools,
                            temperature=0.3,
                            tool_choice="auto",
                            max_completion_tokens=4096,
                        )
                        return response
                    except TooManyRequestsResponseError as e:
                        if attempt == max_attempts - 1:
                            raise
                        wait = getattr(e, "retry_after", None) or 15
                        print(f"Rate Limit Error, retrying in {wait}s (attempt {attempt+1} / {max_attempts})")
                        time.sleep(wait)
            return hackclub_agent_call(messages)

def final_call(messages):
    response = client.chat.completions.create(  # We don't need the tools during response because it will always try to
            model="openai/gpt-oss-120b",       #  use tools, which we don't want after tool use
            messages=messages,
        )
    
    return response

if __name__=="__main__":
    response = agent_call([
        {
            "role": "user",
            "content": "How are you!?!"
        }
    ])
    print(response)