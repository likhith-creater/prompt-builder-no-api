# Prompt Builder & Testing Workspace (No API)

A beginner-friendly Streamlit application that helps you build structured prompts without an API key.

## Fields
- Role
- Character / personality
- Context
- Task
- Constraints
- Output format
- Additional instructions

## Features
- Load ready-made examples.
- Generate a structured prompt.
- Download the prompt as a text file.
- Check whether important prompt sections are filled.
- Copy the generated prompt into ChatGPT and test it manually.

## Run on Windows

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
streamlit run main.py
```

No API key is needed. The app only constructs and displays prompt text. It does not generate an AI answer itself; paste the generated prompt into ChatGPT to get a response.

## GitHub repository

Suggested name: `prompt-builder-no-api`

Description: A no-API prompt engineering playground built with Python and Streamlit. Create structured prompts using role, character, context, task, constraints, and output format, then copy them into an AI chat for testing.
