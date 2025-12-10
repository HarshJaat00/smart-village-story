from groq import Groq
import os
from dotenv import load_dotenv, find_dotenv

# load .env from project root
load_dotenv(find_dotenv())

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL")

def _extract_content_from_choice(choice):
    """
    Robust extractor for various SDK response shapes.
    """
    # try attribute-style: choice.message.content
    msg = getattr(choice, "message", None)
    if msg is not None:
        if hasattr(msg, "content"):
            return msg.content
        try:
            # dict-like
            return msg.get("content")
        except Exception:
            pass

    # try choice.content
    if hasattr(choice, "content"):
        return choice.content
    try:
        return choice.get("content")
    except Exception:
        pass

    # fallback: some responses may have 'text' or str(choice)
    if hasattr(choice, "text"):
        return choice.text
    try:
        return choice.get("text")
    except Exception:
        pass

    return str(choice)

def generate_story(prompt, max_tokens=300, temperature=0.9):
    if not MODEL:
        raise RuntimeError("GROQ_MODEL not set in .env")

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a Hindi village story generator."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=max_tokens,
        temperature=temperature,
    )

    # handle possible shapes for 'choices'
    choices = getattr(response, "choices", None) or response.get("choices", None)
    if not choices:
        raise RuntimeError(f"No choices in response: {response!r}")

    return _extract_content_from_choice(choices[0])
