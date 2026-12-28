import os
import requests

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from functions.text_summarizer import summarize
from requests import HTTPError
from dotenv import load_dotenv

load_dotenv()

HACK_CLUB_API_KEY = os.getenv("HACK_CLUB_API_KEY")
headers = {
    "Authorization": f"Bearer {HACK_CLUB_API_KEY}",
    "Content-Type": "application/json",
}

class Exa_HackClub:
    def ask_web(self, question: str, cite: bool = False) -> str:
        """Answers a question using web search.
        Args:
            question: The question to ask.
            citations: Whether to get source URLs with the answer."""
        try:
            response = requests.post(
                "https://ai.hackclub.com/proxy/v1/exa/answer",
                headers=headers,
                json={
                    "query": question,
                    "numResults": 5,
                },
                timeout=60,
            )

            response.raise_for_status()

            data = response.json()

            answer = data.get("answer", "")

            if not cite:
                return answer

            citations = data.get("citations", [])
            answer += "\n\n## Sources\n"

            for i, citation in enumerate(citations, 1):
                answer += f"\n{i}. [{citation['title']}]({citation['url']})"
            
            return answer

        except HTTPError as e:
            return f"HTTPError"

    def web_contents(self, urls: list[str]) -> str:
        """Fetches clean text, highlights, or an AI summary for URLs you already have.
        ARGS:
            urls: URLs to retrieve webpage content from."""
        try:
            response = requests.post(
                "https://ai.hackclub.com/proxy/v1/exa/contents",
                headers=headers,
                json={
                    "urls": urls,
                },
                timeout=60,
            )
            
            response.raise_for_status()

            data = response.json()
            results = data.get("results", None)

            contents = []

            for result in results:
                title = result.get("title", "Untitled")
                url = result.get("url", "Unknown WRL")
                text = result.get("text", "")

                contents.append(
                    f"#{title}\n"
                    f"URL: {url}\n\n"
                    f"{summarize(text)}"
                )

            return "\n\n---\n\n".join(contents)

        except HTTPError:
            return "HTTPError"


if __name__ == "__main__":
    clss = Exa_HackClub()
    print(clss.ask_web("What is omarchy?"))
    print(clss.web_contents(["https://hackclub.com", "https://ai.hackclub.com"]))