from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv

load_dotenv()

# Model
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

template = """
You are an expert learning assistant.

Your task is to deeply explain the given content in a clear and structured learning-friendly way.

INPUT:
{notes}

INSTRUCTIONS:

- Provide a detailed explanation of the topic (5–10 lines)
- Cover what the concept is, how it works, and why it is important
- Keep it easy to understand but informative

- Provide 3–5 short important points (one-liners)

- Provide 5–10 important questions and answers:
  - Include conceptual questions
  - Include "why" and "how" questions
  - Include commonly asked or interview-style questions
  - Keep answers clear and slightly detailed

RULES:

- Use the given content as primary source
- You may expand slightly if needed for clarity
- Do NOT add unrelated information
- Avoid repetition
- Keep explanations natural and readable

OUTPUT:

Write in this structure:

Description:
<5–10 lines explanation>

Key Notes:
- ...
- ...

Q&A:
Q1: ...
A1: ...

Q2: ...
A2: ...
"""


prompt = PromptTemplate(
    template=template,
    input_variables=["notes", "include_summary", "include_keypoints", "include_qa"],
)

parser = StrOutputParser()

chain = prompt | model | parser


def generate_notes(notes, include_summary, include_keypoints, include_qa):
    formatted_notes = "\n".join([n["text"] for n in notes])

    result = chain.invoke(
        {
            "notes": formatted_notes,
            "include_summary": include_summary,
            "include_keypoints": include_keypoints,
            "include_qa": include_qa,
        }
    )

    return result
