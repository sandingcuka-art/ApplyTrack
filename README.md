# ApplyTrack

ApplyTrack is a small Streamlit application that turns messy job-search notes into a structured, persistent action list. It accepts recruiter emails, meeting notes, interview feedback, or voice transcripts, then uses Google's Gemini API to extract a short summary and actionable tasks.

## Quick start

Run:

```bash
cd ~/ApplyTrack
source venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open `http://localhost:8501` in your browser. Make sure your Gemini API key is configured in `.streamlit/secrets.toml` before using **Organise**.

## What it does

- Converts unstructured text into concise action items.
- Extracts owners and due dates when they are explicitly mentioned.
- Resolves relative dates, such as “next Friday,” using the current date.
- Saves the original notes and generated actions in a local SQLite database.
- Keeps incomplete actions at the top and sorts dated actions by due date.
- Allows users to edit, complete, and delete saved actions.

## Demo workflow

1. Paste a recruiter email, meeting note, interview reminder, or voice transcript into the text box.
2. Select **Organise**.
3. Review the generated summary and action items.
4. Edit task text, owner, or due date if needed.
5. Select **Save** to update an item or **Delete** to remove it.
6. Use the checkbox to mark an item as done.

The app reloads saved items automatically, so actions remain available when the page is refreshed or the app is restarted.

## Project structure

```text
ApplyTrack/
├── app.py                  # Streamlit interface and user interactions
├── ai.py                   # Gemini prompt, response parsing, and validation
├── db.py                   # SQLite database setup and CRUD operations
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
└── samples/
    ├── recruiter_email.txt
    ├── hackathon_notes.txt
    └── voice_note.txt
```

A local database file, `applytrack.db`, is created automatically in the project directory after the app starts.

## How it works

### 1. Input

The user enters or pastes notes into the Streamlit text area in `app.py`.

### 2. AI processing

`ai.organise_notes()` sends the notes to Gemini through the Google Gen AI SDK. The prompt instructs the model to:

- Return valid JSON only.
- Produce a short summary.
- Extract concise action items.
- Include an owner or due date only when supported by the notes.
- Use `null` for unknown values.
- Interpret relative dates from the current date.

The expected response format is:

```json
{
  "summary": "Short summary of the notes",
  "actions": [
    {
      "task": "Send the updated portfolio",
      "owner": "Alex",
      "due_date": "2026-12-30"
    }
  ]
}
```

The app strips optional Markdown code fences and validates the response before saving anything.

### 3. Database storage

`db.py` stores each action in SQLite with:

- A unique numeric ID
- Task text
- Optional owner
- Optional due date
- Completion status
- The original source note

When actions are loaded, incomplete items appear first. Among incomplete items, dated actions are sorted by due date and undated actions appear last. The most recently created item appears first when sort values match.

### 4. Editing and completion

Each saved action is presented in an individual card with editable fields and buttons. Streamlit rerenders the list after changes, and `db.py` immediately updates or deletes the corresponding SQLite row.

## Requirements

- Python 3.10 or newer
- A Gemini API key
- Internet access for AI requests

Python packages used:

- `streamlit` — web interface
- `google-genai` — Gemini API integration
- SQLite — included with Python; no separate database server is required

## Setup

### 1. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Configure Gemini

Create `.streamlit/secrets.toml` in the project directory:

```toml
GEMINI_API_KEY = "your-gemini-api-key"
GEMINI_MODEL = "gemini-3.5-flash-lite"
```

`GEMINI_MODEL` is optional and defaults to `gemini-3.5-flash-lite` if it is omitted.

Keep API keys out of source code and do not commit `.streamlit/secrets.toml` to Git.

### 4. Run the app

```bash
cd ~/ApplyTrack
source venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local address shown in the terminal, usually:

```text
http://localhost:8501
```

## Sample inputs

Three non-sensitive examples are included in `samples/`:

- `recruiter_email.txt` — recruiter follow-up and interview preparation
- `hackathon_notes.txt` — meeting notes with multiple tasks
- `voice_note.txt` — informal, messy spoken notes

Choose one, copy its contents into ApplyTrack, and select **Organise** for a quick demo.

## Live demo script

1. **Problem:** “ApplyTrack turns messy job-hunting notes into a clear action list.”
2. Open `samples/recruiter_email.txt` and copy the text into the app.
3. Select **Organise** and explain that Gemini extracts the summary, tasks, owners, and dates.
4. Edit or save an action to demonstrate that the AI output remains editable.
5. Use the checkbox to mark an item complete.
6. Refresh the page to show that actions persist locally in SQLite.
7. **Conclusion:** “The app combines structured AI extraction, editable workflow management, and local persistence in a lightweight Streamlit interface.”

## Error handling

The app provides on-screen feedback for:

- Empty note input
- A missing Gemini API key
- An empty Gemini response
- Invalid JSON returned by the model
- Invalid response structure
- Other Gemini or network errors

## Data and privacy

- Notes and generated actions are sent to Gemini for processing.
- The source note, action text, owner, due date, and completion status are stored locally in `applytrack.db`.
- Avoid entering passwords, private credentials, or highly sensitive personal information.
- API keys should be stored in Streamlit secrets rather than in source files.

## Resetting demo data

Stop the app and delete `applytrack.db` to clear all saved actions:

```bash
rm applytrack.db
```

Restart the app to recreate an empty database.

## Troubleshooting

### `streamlit` or Python package is not found

Activate the virtual environment, then reinstall dependencies:

```bash
source venv/bin/activate
python -m pip install -r requirements.txt
```

### “Add GEMINI_API_KEY to .streamlit/secrets.toml” appears

Confirm that `.streamlit/secrets.toml` exists and contains a valid `GEMINI_API_KEY`.

### The AI returns invalid JSON

Select **Organise** again. If the problem continues, try a shorter or more clearly structured note or verify that the configured Gemini model is available.

### Port 8501 is already in use

Start the app on another port:

```bash
streamlit run app.py --server.port 8502
```

## Future improvements

- Add authentication for multiple users.
- Add cloud database storage.
- Add calendars or reminder integrations.
- Add browser-side PDF and image input.
- Add automated tests for AI output parsing and database operations.
- Deploy to Streamlit Community Cloud or another hosted platform.
