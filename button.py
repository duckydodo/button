import streamlit as st
import requests
import random

st.set_page_config(page_title="button")

st.markdown(
    """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True
)

def safe_json(url, headers=None):
    try:
        r = requests.get(url, headers=headers, timeout=5)
        r.raise_for_status()
        return r.json()
    except:
        return None

def get_joke():
    data = safe_json(
        "https://icanhazdadjoke.com/",
        {"Accept": "application/json"}
    )
    return data["joke"] if data else None

def get_fact():
    data = safe_json("https://uselessfacts.jsph.pl/random.json?language=en")
    return data["text"] if data else None

def get_image():
    sources = [
        "https://cataas.com/cat",
        "https://randomfox.ca/floof/",
        "https://random.dog/woof.json",
    ]
    url = random.choice(sources)

    if url.endswith(".json"):
        data = safe_json(url)
        return data.get("image") or data.get("url")

    return url

# ONE BUTTON. ONE KEY.
if st.button("button", key="button"):
    choice = random.choice(["joke", "fact", "image"])

    if choice == "joke":
        st.write(get_joke())

    elif choice == "fact":
        st.write(get_fact())

    else:
        st.image(get_image(), use_container_width=True)
