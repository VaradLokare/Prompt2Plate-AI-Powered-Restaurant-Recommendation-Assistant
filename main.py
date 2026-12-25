import os
import argparse
from typing import Optional
from dotenv import load_dotenv
from utils.config import SYSTEM_PROMPT
from google import genai

class LLMClient:
    """Client for calling the Gemini API."""

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the Gemini client.

        Args:
            api_key: Optional Gemini API key.
                     If not provided, use GEMINI_API_KEY
                     from the environment.
        """

        load_dotenv()
        resolved_api_key = api_key or os.getenv("GEMINI_API_KEY")

        if not resolved_api_key:
            raise ValueError(
                "GEMINI_API_KEY is not set. Provide an API key or set "
                "the GEMINI_API_KEY environment variable."
            )

        self.client = genai.Client(api_key=resolved_api_key)
        self.model = "gemini-3.5-flash-lite"

    def call(self, user_query: str) -> str:
        """Call the LLM with the system prompt and user query."""

        if not user_query or not user_query.strip():
            return "Please enter a restaurant question."

        full_prompt = SYSTEM_PROMPT.replace(
            "{user_query}", user_query.strip()
        )

        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=full_prompt,
            )
        except Exception as exc:
            return f"API Error: Unable to generate a response. {exc}"

        try:
            response_text = getattr(response, "text", None)
        except Exception as exc:
            return f"API Error: Unable to read the response. {exc}"

        if not response_text or not response_text.strip():
            return "Empty API response. Please try again."

        return response_text.strip()


class MenuAssistant:
    """Assistant that answers restaurant-related queries using an LLM."""

    def __init__(self):
        """Initialize the menu assistant."""

        load_dotenv()
        self.llm_client = LLMClient()

    def answer(self, query: str) -> str:
        """Answer a user's restaurant-related question."""

        if not query or not query.strip():
            return "Please enter a restaurant question."

        try:
            return self.llm_client.call(query.strip())
        except Exception as exc:
            return f"Error: Unable to process your request. {exc}"



def main(argv: Optional[list[str]] = None):
    print("Restaurant Menu Assistant")
    print("=" * 40)

    parser = argparse.ArgumentParser(
        description="Ask the Restaurant Menu Assistant a question."
    )
    parser.add_argument(
        "query",
        nargs="*",
        help="Your restaurant or dining question.",
    )
    args = parser.parse_args(argv)

    if args.query:
        query = " ".join(args.query)
    else:
        try:
            query = input("User: ").strip()
        except EOFError:
            print("No input received.")
            return

    if not query:
        print("Please enter a question.")
        return

    try:
        assistant = MenuAssistant()
        result = assistant.answer(query)
    except ValueError as exc:
        print(f"Configuration Error: {exc}")
        return

    print(f"\nResponse:\n{result}")


if __name__ == "__main__":
    main()
