from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

from app.memory import conversation_memory
from app.prompts import RESUME_CHATBOT_PROMPT


# =========================================================
# OpenAI Client
# =========================================================

client = OpenAI()


# =========================================================
# Resume Chatbot Response
# =========================================================

def resume_chatbot_response(
    question: str,
    context: str,
):
    """
    Context-aware conversational
    resume assistant.
    """

    # -----------------------------------------------------
    # Store User Query
    # -----------------------------------------------------

    conversation_memory.append(
        {
            "role": "user",
            "content": question,
        }
    )

    # -----------------------------------------------------
    # Build Prompt
    # -----------------------------------------------------

    prompt = RESUME_CHATBOT_PROMPT.format(
        context=context,
        question=question,
    )

    # -----------------------------------------------------
    # Generate LLM Response
    # -----------------------------------------------------

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an expert AI resume advisor "
                    "and hiring consultant."
                ),
            },
            *conversation_memory,
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0.5,
    )

    # -----------------------------------------------------
    # Extract Response
    # -----------------------------------------------------

    chatbot_response = (
        response.choices[0]
        .message
        .content
    )

    # -----------------------------------------------------
    # Store Assistant Response
    # -----------------------------------------------------

    conversation_memory.append(
        {
            "role": "assistant",
            "content": chatbot_response,
        }
    )

    return chatbot_response