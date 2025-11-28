import streamlit as st
import requests
import json

# --------------------
# OLLAMA API CALL
# --------------------
def generate_caption(prompt, tone):
    url = "http://localhost:11434/api/generate"

    full_prompt = f"""
    Write a short tweet/caption.
    Text: {prompt}
    Tone: {tone}
    Max 280 words.
    Keep it catchy and natural. Make it more detailed. Feel free to add many details. A twitter caption should be atleast 3 lines.
    """

    payload = {
        "model": "qwen2.5:1.5b",
        "prompt": full_prompt,
        "stream": True    # IMPORTANT
    }

    # Streaming response
    response = requests.post(url, json=payload, stream=True)

    caption_output = ""

    for line in response.iter_lines():
        if line:
            data = json.loads(line.decode("utf-8"))
            caption_output += data.get("response", "")

            if data.get("done"):
                break

    return caption_output.strip()


# --------------------
# STREAMLIT UI
# --------------------
st.set_page_config(page_title="Caption / Tweet Generator", layout="centered")

st.title("✨ Tweet / Caption Generator (Ollama + Qwen2.5 1.5B)")

text_input = st.text_area("Enter your text:", height=120)

tone = st.selectbox(
    "Choose Tone:",
    ["Casual", "Funny", "Professional", "Inspirational", "Bold", "Friendly", "Romantic"]
)

if st.button("Generate"):
    if not text_input.strip():
        st.warning("Please enter some text first.")
    else:
        with st.spinner("Generating…"):
            caption = generate_caption(text_input, tone)
        st.success("Here's your caption:")
        st.write(f"**{caption}**")
