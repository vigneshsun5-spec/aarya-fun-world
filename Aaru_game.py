import random
import base64
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

NAME = "Aarya"

st.set_page_config(
    page_title=f"{NAME}'s Fun World",
    layout="wide"
)

# -----------------------------
# STYLE
# -----------------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(180deg, #FFF6FB 0%, #FFF9E8 45%, #EAF7FF 100%);
}

.block-container {
    padding-top: 1rem;
    padding-bottom: 2rem;
    max-width: 1150px;
}

h1 {
    text-align: center;
    color: #ff4f87;
    font-size: 2.7rem;
    margin-bottom: 0.2rem;
}

.subtext {
    text-align: center;
    font-size: 1.35rem;
    color: #5f4b66;
    margin-bottom: 0.8rem;
    font-weight: 600;
}

.star-box {
    text-align: center;
    font-size: 1.7rem;
    font-weight: 800;
    color: #5a3d00;
    background: #fff3b0;
    border-radius: 18px;
    padding: 10px 14px;
    margin: 0 auto 1rem auto;
    width: fit-content;
    box-shadow: 0 4px 10px rgba(0,0,0,0.08);
}

.character-card {
    background: linear-gradient(180deg, #ffffff 0%, #fff8fd 100%);
    border-radius: 24px;
    padding: 14px 14px 10px 14px;
    box-shadow: 0 8px 18px rgba(0,0,0,0.10);
    margin-bottom: 18px;
    border: 3px solid #ffe4ef;
}

.character-name {
    text-align: center;
    font-size: 1.35rem;
    font-weight: 800;
    color: #6a3a58;
    margin-top: 8px;
    margin-bottom: 10px;
}

div.stButton > button {
    width: 100%;
    height: 62px;
    font-size: 1.2rem;
    font-weight: 800;
    border-radius: 18px;
    border: none;
    background: linear-gradient(180deg, #ffd86f 0%, #ffc94a 100%);
    color: #2b2b2b;
    box-shadow: 0 4px 10px rgba(0,0,0,0.08);
}

div.stButton > button:hover {
    background: linear-gradient(180deg, #ffcf57 0%, #ffbf1f 100%);
    color: #111111;
}

div.stButton > button:active {
    transform: scale(0.98);
}

.stSuccess {
    border-radius: 16px;
}

.reset-note {
    text-align: center;
    color: #6a5d77;
    font-weight: 600;
    margin-top: 8px;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# DATA
# -----------------------------
PRAISE = [
    f"🌟 Well done, {NAME}!",
    f"🎉 Great job, {NAME}!",
    f"👏 Nice work, {NAME}!",
    f"⭐ Super, {NAME}!",
    f"🥳 Yay, {NAME}!",
    f"🚌 Nice one, {NAME}!",
]

CHARACTERS = [
    {"name": "Bunny", "emoji": "🐰", "image": "Images/bunny.png", "sound": "Sounds/bunny_hi.mp3"},
    {"name": "Pig",   "emoji": "🐷", "image": "Images/pig.png",   "sound": "Sounds/pig_hi.mp3"},
    {"name": "Bus",   "emoji": "🚌", "image": "Images/tayo.png",  "sound": "Sounds/tayo_hi.mp3"},
    {"name": "Cat",   "emoji": "🐱", "image": "Images/cat.png",   "sound": "Sounds/cat_hi.mp3"},
    {"name": "Dog",   "emoji": "🐶", "image": "Images/dog.png",   "sound": "Sounds/dog_hi.mp3"},
    {"name": "Mommy", "emoji": "👩", "image": "Images/mommy.png", "sound": "Sounds/mommy_hi.mp3"},
    {"name": "Daddy", "emoji": "👨", "image": "Images/daddy.png", "sound": "Sounds/daddy_hi.mp3"},
]

# -----------------------------
# SESSION STATE
# -----------------------------
if "stars" not in st.session_state:
    st.session_state.stars = 0

if "celebration_done" not in st.session_state:
    st.session_state.celebration_done = False

if "last_audio" not in st.session_state:
    st.session_state.last_audio = None

if "last_message" not in st.session_state:
    st.session_state.last_message = f"Choose a friend, {NAME}! 😊"

if "show_balloons_now" not in st.session_state:
    st.session_state.show_balloons_now = False

if "audio_nonce" not in st.session_state:
    st.session_state.audio_nonce = 0


# -----------------------------
# HELPERS
# -----------------------------
def autoplay_audio(file_path: str, nonce: int) -> None:
    path = Path(file_path)
    if path.exists():
        audio_bytes = path.read_bytes()
        audio_base64 = base64.b64encode(audio_bytes).decode()
        audio_html = f"""
        <html>
        <body style="margin:0;padding:0;background:transparent;">
            <audio id="audio_{nonce}" autoplay>
                <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mp3">
            </audio>
            <script>
                const audio = document.getElementById("audio_{nonce}");
                if (audio) {{
                    audio.play().catch(function(e) {{
                        console.log("Playback blocked:", e);
                    }});
                }}
            </script>
        </body>
        </html>
        """
        components.html(audio_html, height=0)
    else:
        st.error(f"Audio file not found: {file_path}")


def reward(sound_file: str) -> None:
    st.session_state.stars += 1
    st.session_state.last_audio = sound_file
    st.session_state.last_message = random.choice(PRAISE)
    st.session_state.audio_nonce += 1

    if st.session_state.stars >= 10 and not st.session_state.celebration_done:
        st.session_state.show_balloons_now = True
        st.session_state.celebration_done = True
        st.session_state.last_message = f"🎉 Amazing work, {NAME}! You reached 10 stars!"


# -----------------------------
# HEADER
# -----------------------------
st.title(f"🎈 {NAME}'s Fun World 🎈")
st.markdown(
    f"<div class='subtext'>Choose a friend to hear them say hi, {NAME}!</div>",
    unsafe_allow_html=True
)
st.markdown(
    f"<div class='star-box'>⭐ {NAME}'s Stars: {st.session_state.stars}</div>",
    unsafe_allow_html=True
)

st.success(st.session_state.last_message)

if st.session_state.last_audio:
    autoplay_audio(st.session_state.last_audio, st.session_state.audio_nonce)

if st.session_state.show_balloons_now:
    st.balloons()
    st.session_state.show_balloons_now = False


# -----------------------------
# CHARACTER GRID
# -----------------------------
for row_start in range(0, len(CHARACTERS), 3):
    row = CHARACTERS[row_start:row_start + 3]
    cols = st.columns(3)

    for i, character in enumerate(row):
        with cols[i]:
            st.markdown("<div class='character-card'>", unsafe_allow_html=True)
            st.image(character["image"], use_container_width=True)
            st.markdown(
                f"<div class='character-name'>{character['emoji']} {character['name']}</div>",
                unsafe_allow_html=True
            )

            if st.button(character["name"], key=f"btn_{character['name']}"):
                reward(character["sound"])
                st.rerun()

            st.markdown("</div>", unsafe_allow_html=True)


# -----------------------------
# RESET
# -----------------------------
st.markdown("---")
col1, col2, col3 = st.columns([1, 1, 1])

with col2:
    if st.button("🔁 Start Again"):
        st.session_state.stars = 0
        st.session_state.celebration_done = False
        st.session_state.last_audio = None
        st.session_state.last_message = f"Choose a friend, {NAME}! 😊"
        st.session_state.show_balloons_now = False
        st.session_state.audio_nonce = 0
        st.rerun()

st.markdown(
    "<div class='reset-note'>Tap Start Again to play from zero stars.</div>",
    unsafe_allow_html=True
)