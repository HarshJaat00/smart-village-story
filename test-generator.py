from generator.model_client import generate_story
from generator.prompts import DEFAULT_PROMPT

if __name__ == "__main__":
    prompt = DEFAULT_PROMPT
    story = generate_story(prompt)
    print(story)
