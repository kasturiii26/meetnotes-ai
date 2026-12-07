import os

import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# ---------- Setup ----------
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

st.set_page_config(page_title="AI Meeting Notes Summarizer", page_icon="📝")
st.title("📝 AI Meeting Notes Summarizer")
st.write(
    "Upload a meeting recording or paste a transcript to get a summary, "
    "key decisions and action items."
)

if not api_key:
    st.error("GROQ_API_KEY not found. Add it to your .env file and restart the app.")
    st.stop()

client = Groq(api_key=api_key)

WHISPER_MODEL = "whisper-large-v3-turbo"
LLM_MODEL = "openai/gpt-oss-120b"

PROMPT = """You are an expert meeting assistant.
Read the meeting transcript and produce clear, professional notes in Markdown
using exactly these sections:

## Summary
 A concise summary of the meeting.

## Key Decisions
Bullet list of decisions that were made.

## Action Items
A table with columns: Task | Owner | Deadline

Rules:
- Use only information from the transcript. Never invent names, tasks or dates.
- If an owner or deadline is not mentioned, write "Not mentioned".
- If there are no decisions or action items, write "None mentioned".
"""


# ---------- Helper functions ----------
def transcribe(audio_file) -> str:
    """Convert audio to text using Groq's Whisper."""
    result = client.audio.transcriptions.create(
        file=(audio_file.name, audio_file.getvalue()),
        model=WHISPER_MODEL,
    )
    return result.text


def summarize(transcript: str) -> str:
    """Turn a transcript into structured meeting notes."""
    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": transcript},
        ],
        temperature=0.3,
    )
    return response.choices[0].message.content


# ---------- UI ----------
tab_audio, tab_text = st.tabs(["🎙️ Upload audio", "📄 Paste transcript"])

with tab_audio:
    audio = st.file_uploader(
        "Upload a recording (max 25 MB)",
        type=["mp3", "wav", "m4a", "mp4", "webm"],
    )
    if audio and st.button("Transcribe & Summarize", key="audio_btn"):
        try:
            with st.spinner("Transcribing audio..."):
                st.session_state.transcript = transcribe(audio)
            with st.spinner("Writing meeting notes..."):
                st.session_state.notes = summarize(st.session_state.transcript)
        except Exception as e:
            st.error(f"Something went wrong: {e}")

with tab_text:
    pasted = st.text_area("Paste your meeting transcript here", height=250)
    if st.button("Summarize", key="text_btn"):
        if not pasted.strip():
            st.warning("Please paste a transcript first.")
        else:
            try:
                st.session_state.transcript = pasted
                with st.spinner("Writing meeting notes..."):
                    st.session_state.notes = summarize(pasted)
            except Exception as e:
                st.error(f"Something went wrong: {e}")

# ---------- Results ----------
if st.session_state.get("notes"):
    st.divider()
    st.subheader("Meeting Notes")
    st.markdown(st.session_state.notes)

    st.download_button(
        "⬇️ Download notes",
        data=st.session_state.notes,
        file_name="meeting_notes.md",
        mime="text/markdown",
    )

    with st.expander("View full transcript"):
        st.write(st.session_state.transcript)