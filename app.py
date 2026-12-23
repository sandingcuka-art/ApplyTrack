import json
import streamlit as st

import ai
import db

st.set_page_config(page_title="ApplyTrack", page_icon="✅", layout="wide")
st.title("ApplyTrack")
st.caption("Turn messy job-hunting notes into a clear action list.")

db.init_db()

try:
    api_key = st.secrets.get("GEMINI_API_KEY")
    model = st.secrets.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
except Exception:
    api_key = None
    model = "gemini-3.5-flash-lite"

notes = st.text_area("Paste an email, meeting notes, or voice transcript", height=180)
organise = st.button("Organise", type="primary", use_container_width=True)

if organise:
    if not notes.strip():
        st.error("Paste some notes before organising.")
    elif not api_key:
        st.error("Add GEMINI_API_KEY to .streamlit/secrets.toml.")
    else:
        try:
            with st.spinner("Organising your notes..."):
                result = ai.organise_notes(notes, api_key, model)
            db.add_items(result["actions"], notes)
            st.success(result["summary"])
        except json.JSONDecodeError:
            st.error("The AI returned invalid JSON. Please try again.")
        except Exception as exc:
            st.error(f"Could not organise these notes: {exc}")

st.divider()
st.subheader("Your actions")

items = db.list_items()
if not items:
    st.info("No actions yet. Paste notes above to get started.")
else:
    for item in items:
        with st.container(border=True):
            col_done, col_fields = st.columns([0.08, 0.92])
            with col_done:
                done = st.checkbox(
                    "Done",
                    value=bool(item["done"]),
                    key=f"done_{item['id']}",
                    label_visibility="collapsed",
                )
            with col_fields:
                with st.form(key=f"form_{item['id']}"):
                    task = st.text_input("Task", value=item["task"])
                    owner_col, due_col = st.columns(2)
                    with owner_col:
                        owner = st.text_input("Owner", value=item["owner"] or "")
                    with due_col:
                        due_date = st.text_input(
                            "Due date (YYYY-MM-DD)",
                            value=item["due_date"] or "",
                        )
                    save_col, delete_col = st.columns([0.5, 0.5])
                    with save_col:
                        saved = st.form_submit_button("Save")
                    with delete_col:
                        deleted = st.form_submit_button("Delete")

                if saved:
                    db.update_item(item["id"], task, owner, due_date, done)
                    st.rerun()
                if deleted:
                    db.delete_item(item["id"])
                    st.rerun()

            if done != bool(item["done"]):
                db.update_item(item["id"], item["task"], item["owner"], item["due_date"], done)
                st.rerun()
