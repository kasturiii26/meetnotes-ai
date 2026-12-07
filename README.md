📝 MeetNotes AI
AI-powered meeting notes summarizer. Upload a meeting recording or paste a transcript and get a clear summary, key decisions and action items in seconds.
🔗 Live demo: https://meetnotes-ai.streamlit.app/
�
Load image
🚩 Problem
Taking notes during meetings is slow, and important decisions and tasks often get missed. MeetNotes AI turns a raw recording into structured, shareable notes automatically.
✨ Features
🎙️ Upload audio or video recordings (MP3, WAV, M4A, MP4, WebM)
📄 Or paste a transcript directly
🧠 AI-generated summary, key decisions and action items (task, owner, deadline)
🚫 Does not invent details. If an owner or deadline isn't mentioned, it says so
⬇️ Download the notes as a Markdown file
🔍 View the full transcript
🛠️ Tech Stack
Part
Technology
Language
Python
UI
Streamlit
Speech-to-text
Whisper (whisper-large-v3-turbo) via Groq API
Summarization
openai/gpt-oss-120b via Groq API
Config
python-dotenv
⚙️ How It Works
Code
🚀 Run Locally
Audio file → Whisper transcription → Transcript → LLM with structured prompt → Summary + Decisions + Action items
Clone the repo
git clone https://github.com/kasturiii26/meetnotes-ai.git
cd meetnotes-ai
Bash
Install dependencies
pip install -r requirements.txt
Bash
GROQ_API_KEY=your_key_here
Add your API key. Get a free key from console.groq.com, then create a file named .env in the project folder:
Code
Run the app
Bash
streamlit run app.py
📖 How to Use
Open the Upload audio tab, choose a recording (max 25 MB) and click Transcribe & Summarize.
Or open the Paste transcript tab, paste your text and click Summarize.
Read the notes and click Download notes to save them.
🔮 Future Improvements
Speaker identification
Export notes as PDF or Word
Support for longer recordings
Multi-language meetings
👩‍💻 Author
Kasturi
Diploma student | Generative AI and Python enthusiast
🔗 LinkedIn · 💻 GitHub
📄 License
This project is licensed under the MIT License.
