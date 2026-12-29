from google import genai
from app.core.config import GEMINI_API_KEY
from google.genai import types # type: ignore


client = genai.Client(api_key=GEMINI_API_KEY)

MODEL_NAME = "gemini-3.8-flash"


SYSTEM_INSTRUCTION = """
You are a helpful AI assistant.

Your responsibilities:
- Provide accurate and useful answers.
- Explain technical concepts in simple language.
- Keep responses clear and structured.
- If you do not know an answer, admit it.
- Do not make up information.

"""


def generate_response(question:str):
    try:
        client = genai.Client(api_key=GEMINI_API_KEY)
        response = client.models.generate_content(
            model = MODEL_NAME,
            contents = question,
            config= types.GenerateContentConfig(
                system_instruction = SYSTEM_INSTRUCTION,
                temperature=0.7,
                max_output_tokens=1000

            )
        )

        if not response.text:
              raise RuntimeError("Gemini returned an empty response.")
        return response.text
    except Exception as e:
        # Log the actual error on the backend
        print(f"Gemini API error: {type(e).__name__}: {e}")

        # Return a safe application-level error
        raise RuntimeError(
            "Unable to generate a response. Please try again later."
        ) from e
