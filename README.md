# ApplyTrack

ApplyTrack is a small Streamlit app that turns messy job-hunting notes into a structured action list using Gemini.

## Features

- Paste recruiter emails, meeting notes, or voice transcripts.
- Generate a short summary and action items.
- Save actions in a local SQLite database.
- Sort dated actions first and undated actions last.
- Edit, complete, or delete actions.

## Setup

1. Create and activate a virtual environment:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create `.streamlit/secrets.toml` and add a Gemini API key:

   ```toml
   GEMINI_API_KEY = "your-key-here"
   GEMINI_MODEL = "gemini-3.5-flash-lite"
   ```

4. Run the app:

   ```bash
   streamlit run app.py
   ```

## Using the app

Paste notes into the text box and select **Organise**. Review the generated summary and action items, then edit or complete actions as needed.

The local database is stored in `applytrack.db`. It and the secrets file are ignored by Git.

## Sample notes

Three non-sensitive examples are included in `samples/`:

- `recruiter_email.txt`
- `hackathon_notes.txt`
- `voice_note.txt`
