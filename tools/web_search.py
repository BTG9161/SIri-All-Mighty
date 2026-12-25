import os
import requests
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

    def web_contents(self, URL: list):
        """Fetches clean text, highlights, or an AI summary for URLs you already have.
        ARGS:
            """
        try:
            response = requests.post(
                "https://ai.hackclub.com/proxy/v1/exa/contents",
                headers=headers,
                json={
                    "urls": URL,
                },
                timeout=60,
            )
            
            response.raise_for_status()

            data = response.json()
            results = data.get("results", None)
            text = results[0].get("text", "")

            return text

        except HTTPError:
            return "HTTPError"


if __name__ == "__main__":
    clss = Exa_HackClub()
    while True:
        inpt = input("Input: ")
        print(clss.web_contents(["https://hackclub.com", "https://ai.hackclub.com"]))