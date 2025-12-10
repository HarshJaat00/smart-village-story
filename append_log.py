import csv
from datetime import datetime
from generator.model_client import generate_story
from generator.prompts import DEFAULT_PROMPT
import os

PROMPT = DEFAULT_PROMPT
story = generate_story(PROMPT)

date = datetime.now().strftime("%Y-%m-%d")
row = [date, PROMPT, story]
path = os.path.join("data", "logs.csv")

# ensure data folder exists
os.makedirs("data", exist_ok=True)

# write header if file empty
write_header = not os.path.exists(path) or os.path.getsize(path) == 0

with open(path, "a", encoding="utf8", newline="") as f:
    writer = csv.writer(f)
    if write_header:
        writer.writerow(["date", "prompt", "output"])
    writer.writerow(row)

print("Appended to", path)
