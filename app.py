import streamlit as st
from generator.model_client import generate_story
from generator.prompts import DEFAULT_PROMPT, SYSTEM_MESSAGE

st.title("Smart Village Story — Generator")

prompt = st.text_area("Prompt", value=DEFAULT_PROMPT, height=120)
max_tokens = st.slider("Max tokens", 100, 1500, 300)
temperature = st.slider("Temperature", 0.0, 1.0, 0.9)

if st.button("Generate"):
    with st.spinner("Generating..."):
        out = generate_story(prompt, max_tokens=max_tokens, temperature=temperature)
        st.subheader("Generated Story")
        st.write(out)
        if st.button("Append to log"):
            import csv, os
            from datetime import datetime
            path = os.path.join("data", "logs.csv")
            os.makedirs("data", exist_ok=True)
            write_header = not os.path.exists(path) or os.path.getsize(path) == 0
            with open(path,"a",encoding="utf8",newline="") as f:
                writer = csv.writer(f)
                if write_header:
                    writer.writerow(["date","prompt","output"])
                writer.writerow([datetime.now().strftime("%Y-%m-%d"), prompt, out])
            st.success("Appended to data/logs.csv")
