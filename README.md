# ECE AI Chatbot

A syllabus-focused assistant for Electronics and Communication Engineering students. The Streamlit app lets a student choose a subject, enter a question, and receive a response from the locally running Ollama `phi3` model using the selected subject's syllabus as context.

## Features

- ECE branch selection and five supported subjects: VLSI Design, Microprocessors & Microcontrollers, Digital Signal Processing (DSP), Signals and Systems, and Wireless Communication.
- Syllabus-grounded question answering through a local Ollama model (`phi3`).
- In-session chat history.
- Light and dark appearance toggle.
- Recommended YouTube course playlist for each subject.
- Friendly notice for image or diagram questions; image understanding is not currently implemented.
- Optional command-line interface in `backend.py`.

## Technology

| Area | Technology |
| --- | --- |
| User interface | Streamlit |
| Language | Python 3.10+ |
| Local language model | Ollama with `phi3` |
| Image loading | Pillow |
| Syllabus data | JSON |

## Project layout

```text
AI_ChatBot/
├── app.py                 # Streamlit application entry point
├── backend.py             # Optional interactive command-line interface
├── data.json              # ECE subjects, syllabus text, and course links
├── requirements.txt       # Python dependencies
├── assets/
│   ├── logo.png           # Logo displayed by the Streamlit app
│   ├── background.jpg     # Existing background asset
│   └── chatbot.png        # Existing placeholder; not currently used
└── styles/
    └── style.css          # Existing placeholder; styling is currently in app.py
```

## Prerequisites

- Python 3.10 or newer.
- [Ollama](https://ollama.com/download) installed and available on your command line.
- The Ollama `phi3` model. The first download requires an internet connection and enough disk space for the model.

## Setup and run

Open a terminal in the project directory.

### Windows PowerShell

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
ollama pull phi3
streamlit run app.py
```

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
ollama pull phi3
streamlit run app.py
```

Ollama normally runs as a background service after installation. If it is not running, start it in a separate terminal with `ollama serve`, then run the Streamlit command. Streamlit prints the local URL, usually `http://localhost:8501`.

To use the optional command-line interface instead:

```bash
python backend.py
```

Enter the branch (`ECE`), one of the supported subject names, and your question when prompted.

## Syllabus data

`data.json` contains the branch name, subject name, syllabus text, and a recommended YouTube playlist for each supported subject. Keep this file in the project root when running either entry point. The current app supports the ECE branch and the five subjects listed above.

## How answers are generated

The application sends the selected subject's syllabus and the question to `ollama run phi3` through standard input. The prompt asks the model to answer concisely using the provided syllabus. Model responses can still be inaccurate, so verify important academic details against course materials.

## Privacy and credentials

- The project currently uses a local Ollama model and has no cloud AI API key or credential configuration.
- Questions and syllabus text are passed to the locally installed Ollama process; this code does not send them to a hosted AI API.
- Do not commit `.env` files, Streamlit secrets, API keys, tokens, passwords, or personal data if you add them later.
- The YouTube playlist URLs in `data.json` are public course links, not credentials.

## Troubleshooting

- If the model is missing, run `ollama pull phi3` and try again.
- If Ollama cannot be reached, make sure its service is running (`ollama serve` in a separate terminal when needed).
- If the response is empty, check that `ollama list` includes `phi3` and that the Ollama command works from the same terminal.
- Run the application from the project root so `data.json` and `assets/logo.png` resolve correctly.

## Current scope

The app provides text answers only; it does not analyze images or diagrams. The visible layout and theme styles are defined in `app.py`; the existing `styles/style.css` and `assets/chatbot.png` are empty placeholders and are not used by the app.
