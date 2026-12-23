# The Christmas Chronicles 🎄

A phone-friendly interactive Christmas game made with Python + Streamlit.

## Run locally
1. Install Python 3.9 or newer.
2. Open a terminal in this folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the game:
   ```bash
   streamlit run app.py
   ```
5. Open the local URL shown in the terminal.

## Personalise before sharing
Open `app.py` and edit these three values near the top:
- `RECIPIENT_NAME = "Oneli"`
- `FROM_NAME = "Someone who wanted to make you smile"`
- `FINAL_MESSAGE = (...)`

Use a name or sign-off that feels natural to you. Avoid adding private details she has not agreed to share.

## Share it as a link
Deploy the folder to Streamlit Community Cloud:
1. Create a GitHub repository and upload `app.py` and `requirements.txt`.
2. Sign in to https://share.streamlit.io/
3. Choose the repository, branch, and `app.py` as the main file.
4. Deploy and send the resulting public app URL to her on WhatsApp.

The game is designed for mobile browsers. The player does not need Python installed.
