import random
import streamlit as st

st.set_page_config(
    page_title="The Christmas Chronicles",
    page_icon="🎄",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# --------------------------- Personalisation ---------------------------
# Change these values before sharing the game.
RECIPIENT_NAME = "Oneli"
FROM_NAME = "Someone who wanted to make you smile"
FINAL_MESSAGE = (
    "Not every Christmas gift comes wrapped in paper. "
    "Sometimes, the nicest gifts are little moments made with care. "
    "I hope this tiny adventure brought a smile to your day. "
    "Merry Christmas, Oneli! 🎄✨"
)

# --------------------------- Styling ---------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');
:root { color-scheme: dark; }
.stApp {
  background:
    radial-gradient(ellipse at 15% 0%, rgba(39,105,126,.34), transparent 38%),
    radial-gradient(ellipse at 90% 15%, rgba(113,67,112,.23), transparent 34%),
    linear-gradient(160deg, #071923 0%, #0b2630 48%, #101b2b 100%);
  color: #f5f2e9;
  font-family: 'DM Sans', sans-serif;
}
.block-container { max-width: 760px; padding-top: 1.5rem; padding-bottom: 3rem; }
h1,h2,h3 { font-family: 'Playfair Display', serif !important; color: #fff8e9; }
.hero {
  padding: 1.5rem 1.2rem; border: 1px solid rgba(232,216,174,.22);
  border-radius: 24px; text-align: center;
  background: linear-gradient(135deg, rgba(20,64,74,.82), rgba(31,38,61,.82));
  box-shadow: 0 16px 45px rgba(0,0,0,.20);
}
.kicker { letter-spacing: .22em; text-transform: uppercase; color: #c9d9d4; font-size: .68rem; }
.hero-title { font-family: 'Playfair Display',serif; font-size: clamp(2.1rem, 8vw, 3.5rem); line-height: 1.06; margin: .6rem 0; color: #fff3d7; }
.hero-sub { color: #d6e3df; font-size: .96rem; }
.panel {
  background: rgba(245,245,235,.07); border: 1px solid rgba(235,231,212,.14);
  border-radius: 18px; padding: 1.05rem 1.1rem; margin: .8rem 0;
}
.smallcaps { color: #b9d2cc; letter-spacing: .12em; font-size: .7rem; text-transform: uppercase; }
.story { font-family: 'Playfair Display',serif; font-size: 1.2rem; line-height: 1.55; color: #fff4df; }
div.stButton > button, div.stFormSubmitButton > button {
  border-radius: 14px; min-height: 2.8rem; border: 1px solid rgba(233,220,181,.3);
  background: linear-gradient(135deg,#d9b978,#b88b50); color: #17252a;
  font-weight: 700; width: 100%;
}
div.stButton > button:hover, div.stFormSubmitButton > button:hover {
  border-color: #f7e7bc; color: #071923; background: #eed39a;
}
.stTextInput input, .stSelectbox div[data-baseweb="select"] {
  border-radius: 12px;
}
div[data-testid="stProgress"] > div > div { background: #d9b978; }
footer {visibility:hidden;}
hr { border-color: rgba(235,231,212,.16); }
</style>
""", unsafe_allow_html=True)

# --------------------------- State ---------------------------
def init_state():
    defaults = {
        "stage": "welcome",
        "path": None,
        "riddle_index": 0,
        "riddle_solved": [],
        "quiz_index": 0,
        "quiz_answers": [],
        "stars": 0,
        "arcade_round": 0,
        "arcade_done": False,
        "ending_seen": False,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

init_state()

def go(stage):
    st.session_state.stage = stage
    st.rerun()

def header():
    st.markdown("""
    <div class="hero">
      <div class="kicker">A little Christmas adventure</div>
      <div class="hero-title">The Christmas<br>Chronicles</div>
      <div class="hero-sub">A little mystery · a little magic · a little festive fun</div>
      <div style="font-size:2rem;margin-top:.8rem">❄️ ✨ 🎄 ✨ ❄️</div>
    </div>
    """, unsafe_allow_html=True)

def progress():
    stages = ["welcome", "story", "riddles", "quiz", "arcade", "ending"]
    idx = stages.index(st.session_state.stage) if st.session_state.stage in stages else 0
    st.progress((idx + 1) / len(stages))
    st.caption(f"CHAPTER {idx + 1} OF {len(stages)}")

header()
if st.session_state.stage != "welcome":
    progress()

# --------------------------- Welcome ---------------------------
if st.session_state.stage == "welcome":
    st.markdown(f"""
    <div class="panel" style="text-align:center;margin-top:1rem">
      <div class="smallcaps">A message for {RECIPIENT_NAME}</div>
      <p class="story">The snow has covered the little village, the lights are glowing, and a curious invitation has arrived with your name on it...</p>
      <p style="color:#c9d9d4">You have been invited to solve a Christmas mystery. Ready?</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("### Before the adventure begins…")
    st.write("Choose the kind of Christmas evening you would enjoy most.")
    path = st.radio(
        "Your choice",
        ["A quiet cabin with a book 📖", "A midnight adventure under the stars 🌌", "A cosy movie night with hot chocolate ☕"],
        label_visibility="collapsed",
    )
    if st.button("Accept the invitation ✨"):
        st.session_state.path = path
        go("story")

# --------------------------- Story ---------------------------
elif st.session_state.stage == "story":
    st.markdown("### Chapter 1 · The invitation")
    path_line = {
        "A quiet cabin with a book 📖": "The village librarian hands you an old book. A golden page begins to glow.",
        "A midnight adventure under the stars 🌌": "A silver compass points towards the forest, where a trail of tiny lights appears.",
        "A cosy movie night with hot chocolate ☕": "A message appears on the cinema screen: 'The real story is waiting outside.'",
    }[st.session_state.path]
    st.markdown(f'<div class="panel"><p class="story">{path_line}</p><p>Inside the message is a clue: “Where winter leaves its signature, the first secret waits.”</p></div>', unsafe_allow_html=True)
    st.write("Where will you look?")
    choice = st.radio("Choose a place", ["The frozen lake 🧊", "The old clock tower 🕰️", "The Christmas tree in the square 🎄"], label_visibility="collapsed")
    if st.button("Explore the location"):
        st.session_state.story_choice = choice
        go("riddles")

# --------------------------- Riddles ---------------------------
elif st.session_state.stage == "riddles":
    riddles = [
        ("I have a face and two hands, but no arms or legs. What am I?", ["A clock", "A snowman", "A book"], "A clock"),
        ("I fall in winter but never get hurt. I can cover rooftops without a blanket. What am I?", ["A leaf", "Snow", "A star"], "Snow"),
        ("I shine in the night, but I am not the moon. I can guide a traveller from far away. What am I?", ["A star", "A candle", "A window"], "A star"),
    ]
    i = st.session_state.riddle_index
    st.markdown("### Chapter 2 · The three clues")
    st.write("The next page of the Christmas map is locked. Solve the riddles to reveal it.")
    if i < len(riddles):
        question, options, answer = riddles[i]
        st.markdown(f'<div class="panel"><div class="smallcaps">Riddle {i+1} of 3</div><p class="story">{question}</p></div>', unsafe_allow_html=True)
        selected = st.radio("Your answer", options, key=f"riddle_{i}", label_visibility="collapsed")
        if st.button("Unlock clue 🔐"):
            if selected == answer:
                st.success("Correct! A little sparkle appears on the map. ✨")
                st.session_state.riddle_solved.append(True)
                st.session_state.riddle_index += 1
                if st.session_state.riddle_index == len(riddles):
                    st.balloons()
                st.rerun()
            else:
                st.warning("Not quite. Take another look and try again.")
    else:
        st.markdown('<div class="panel"><p class="story">Three clues solved. The map glows, revealing a hidden room beneath the Christmas tree.</p></div>', unsafe_allow_html=True)
        if st.button("Enter the hidden room"):
            go("quiz")

# --------------------------- Quiz ---------------------------
elif st.session_state.stage == "quiz":
    questions = [
        ("Pick a setting for a perfect story.", ["A mysterious forest 🌲", "A city full of lights 🌃", "A quiet seaside town 🌊"]),
        ("Choose a superpower for one evening.", ["Pause time ⏳", "Understand every language 🌍", "Visit any place instantly ✨"]),
        ("What makes a character unforgettable?", ["A kind heart 💛", "A sharp mind 🧩", "A brave spirit 🦁"]),
    ]
    i = st.session_state.quiz_index
    st.markdown("### Chapter 3 · A little about you")
    st.write("The room contains a glowing book. It asks three questions before revealing its final page.")
    if i < len(questions):
        question, options = questions[i]
        st.markdown(f'<div class="panel"><div class="smallcaps">Question {i+1} of 3</div><p class="story">{question}</p></div>', unsafe_allow_html=True)
        answer = st.radio("Choose one", options, key=f"quiz_{i}", label_visibility="collapsed")
        if st.button("Save my answer"):
            st.session_state.quiz_answers.append(answer)
            st.session_state.quiz_index += 1
            st.rerun()
    else:
        st.markdown('<div class="panel"><p class="story">The book closes gently. It seems to have learned that every good story is shaped by the choices of its main character.</p></div>', unsafe_allow_html=True)
        if st.button("Continue to the star challenge ⭐"):
            go("arcade")

# --------------------------- Arcade ---------------------------
elif st.session_state.stage == "arcade":
    st.markdown("### Chapter 4 · Catch the Christmas stars")
    st.write("A little shooting star has crossed the sky. Catch the golden star by choosing the correct window.")
    st.caption("You have 5 attempts. Each successful catch earns one star.")
    if not st.session_state.arcade_done:
        if st.session_state.arcade_round == 0:
            st.session_state.target = random.randint(1, 3)
        st.markdown(f'<div class="panel" style="text-align:center"><div class="smallcaps">Attempt {st.session_state.arcade_round+1} / 5</div><div style="font-size:2.4rem">🌌　✨　🌠</div><p class="story">Which patch of sky holds the golden star?</p></div>', unsafe_allow_html=True)
        cols = st.columns(3)
        for n, label in enumerate(["Left 🌟", "Middle ✨", "Right ⭐"], start=1):
            with cols[n-1]:
                if st.button(label, key=f"sky_{st.session_state.arcade_round}_{n}"):
                    if n == st.session_state.target:
                        st.session_state.stars += 1
                        st.toast("You caught a star! ✨")
                    else:
                        st.toast("The star slipped behind a cloud. Keep going!")
                    st.session_state.arcade_round += 1
                    if st.session_state.arcade_round >= 5:
                        st.session_state.arcade_done = True
                    else:
                        st.session_state.target = random.randint(1, 3)
                    st.rerun()
    else:
        st.markdown(f'<div class="panel" style="text-align:center"><div style="font-size:2.5rem">🌟 🌟 🌟</div><p class="story">You caught {st.session_state.stars} out of 5 stars!</p><p>Even a cloudy sky has its bright moments.</p></div>', unsafe_allow_html=True)
        if st.button("Reveal the final page 🎁"):
            go("ending")

# --------------------------- Ending ---------------------------
elif st.session_state.stage == "ending":
    st.markdown("### The final chapter · A little Christmas surprise")
    st.balloons()
    st.markdown(f"""
    <div class="panel" style="text-align:center;padding:1.5rem">
      <div style="font-size:2.5rem">🎁</div>
      <div class="smallcaps">A little note for {RECIPIENT_NAME}</div>
      <p class="story">{FINAL_MESSAGE}</p>
      <div style="font-size:1.7rem;margin-top:1rem">❄️ 🎄 ✨</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown(f'<p style="text-align:center;color:#b9d2cc">Made with a little Python magic · {FROM_NAME}</p>', unsafe_allow_html=True)
    st.markdown("---")
    st.write("Your Christmas adventure stats")
    c1, c2 = st.columns(2)
    c1.metric("Riddles solved", f"{len(st.session_state.riddle_solved)}/3")
    c2.metric("Stars caught", f"{st.session_state.stars}/5")
    if st.button("Play the adventure again 🔄"):
        for key in ["stage","path","riddle_index","riddle_solved","quiz_index","quiz_answers","stars","arcade_round","arcade_done","ending_seen"]:
            if key in st.session_state:
                del st.session_state[key]
        go("welcome")

st.markdown("""
<div style="text-align:center;color:rgba(218,229,222,.55);font-size:.72rem;margin-top:2rem">
  A small world made for one Christmas smile · ✦
</div>
""", unsafe_allow_html=True)
