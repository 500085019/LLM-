from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from app.core.config import GEMINI_API_KEY
from langchain_google_genai import ChatGoogleGenerativeAI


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
        llm = ChatGoogleGenerativeAI(
            model_name=MODEL_NAME,
            google_api_key=GEMINI_API_KEY,
            temperature=0.7,
            max_output_tokens=1000

        )
        prompt = ChatPromptTemplate.from_messages(
            [
                ("system", SYSTEM_INSTRUCTION),
                ("user", question)
        
            ]
        )
        output_parser = StrOutputParser()

        chain = prompt | llm | output_parser

        response = chain.invoke({
            "question": question
        })
        if not response:
            raise RuntimeError("Gemini returned an empty response.")

        return response

    except Exception as e:

        print(f"LangChain/Gemini error: {type(e).__name__}: {e}")

        raise RuntimeError(
            "Unable to generate a response. Please try again later."
        ) from e