# Expense Tracker

A small expense entry app built with Python and Streamlit.

## About this project

This is my first project on the path of learning Python. I built it to practice Python fundamentals and turn them into a simple, interactive web app. It is an early learning project, and I plan to keep improving it as I learn.

## What it does

- Collects an expense name, amount, date, category, and optional description.
- Displays the submitted expense details.

**Current limitation:** Expenses are not saved. A submitted entry is shown for that run and is lost after the next app rerun or restart.

## Built with

- Python
- [Streamlit](https://streamlit.io/)

## Run locally

1. Install Python.
2. Clone this repository and open its folder in a terminal.
3. Create and activate a virtual environment:

   **macOS / Linux**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   **Windows PowerShell**

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

4. Install the app dependency:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Start the app:

   ```bash
   streamlit run app.py
   ```

## Next steps

- Keep submitted expenses in an in-app list.
- Add input validation and useful summaries.
- Save expenses between app sessions.
