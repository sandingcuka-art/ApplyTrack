# ApplyTrack

ApplyTrack is a small AI-powered organiser for job hunting. This describes what you're planning to build, so update it to match what actually works before you submit.

The problem
Applications come with job ads, recruiter emails and your own notes, each with its own tasks and closing dates. It's easy to lose track of what's due and what you've already done.

What it does
You paste in any messy text, and ApplyTrack uses AI to write a short summary and pull out action items, with an owner and due date where the text gives them. It saves those items in one list, sorted by due date, where you can edit them or mark them done.

# steps

1. Set up (GitHub and your computer)
Create a public repo called applytrack and clone it. Add a .gitignore containing .env, .streamlit/secrets.toml, *.db and venv/, then create a virtual environment and run pip install streamlit google-genai.

2. Get an AI key
Create a free key in Google AI Studio and save it as GEMINI_API_KEY in .streamlit/secrets.toml. Check there which models are currently free.

3. Build the screen (app.py)
Add a title, a text box for notes and an "Organise" button. Run it with streamlit run app.py.

4. Connect the AI (ai.py)
Send the notes and today's date to the model. Ask for JSON with a summary and a list of actions, each with task, owner and due_date, using null when the text doesn't say.

5. Save the items (db.py)
Create a SQLite table with id, task, owner, due_date, done and source_note.

6. Show and manage the list
Sort by due date, with undated items at the bottom. Let yourself edit items and tick them off.

7. Handle problems
Show a clear message for empty text, a failed AI call or a reply that isn't valid JSON.

8. Test with three samples
Try a recruiter email, hackathon meeting notes and a messy voice-note transcript with no dates. Put them in a samples/ folder, without private details.

9. Finish and submit
Write the README, add requirements.txt, check no keys were committed, and test the run steps from a fresh clone. Then resubmit the form with your repo link.
