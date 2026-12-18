
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()


def generate_answer(question, retrieved_results):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in .env file.")

    if not retrieved_results:
        return "No relevant information was found in the uploaded papers."

    client = genai.Client(api_key=api_key)

    context = ""

    for index, result in enumerate(retrieved_results, start=1):
        chunk = result["chunk"]
        paper_name = result.get("paper_name", "Unknown paper")

        context += f"""
Source {index}:
Paper: {paper_name}
Page: {chunk['page']}
Text:
{chunk['text']}
--------------------------------
"""

    prompt = f"""
You are ResearchMate, an AI scientific research assistant.

Answer the user's question using ONLY the information
provided in the scientific paper excerpts below.

IMPORTANT RULES:
1. Use only the provided context.
2. Do not invent facts or references.
3. If the context is insufficient, clearly say so.
4. Write a clear and well-structured answer.
5. Identify the paper name and page number for every source.
6. Use this citation format:
   [Paper Name, Page X]
7. Distinguish information from different papers.

SCIENTIFIC PAPER EXCERPTS:
{context}

USER QUESTION:
{question}

Write the answer in clear English.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
