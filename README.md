# Zivo

Zivo is a Windows voice and text assistant with a warm, playful web interface. It understands natural-language commands with Gemini and routes them to local tools for applications, websites, files, folders, media, live web answers, and code generation.

<p align="center">
  <img src="assets/New-UI.png" alt="Zivo assistant interface" width="900">
</p>

## Features

- Voice commands in browsers that support the Web Speech API
- Text commands through the on-screen command bar
- Spoken responses through browser text-to-speech
- Opening desktop applications
- Opening websites in the default browser
- Playing songs or videos in Spotify and YouTube
- Creating files and folders on Desktop, Documents, or Downloads
- Generating, executing, opening, and downloading code
- Live web search with Gemini Google Search grounding
- Local command routing for fast handling of common requests

## Supported Commands

### Applications

```text
open chrome
open calculator
launch notepad
open excel
open paint
open command prompt
open file explorer
```

### Websites

```text
open youtube
open spotify
open github
go to instagram
open google maps
open chatgpt
```

### Media

```text
play samajavaragamana on spotify
play Python tutorial on youtube
```

### Files and folders

```text
create a.txt on desktop
create a file named notes.txt in documents
create Aastha excel file on desktop
create a folder named Projects on desktop
create notes folder in downloads
```

Supported file locations include `desktop`, `documents`, and `downloads`. Zivo can also recognize file types such as text, Excel, Word, PDF, Python, Java, JavaScript, HTML, CSS, C, C++, JSON, CSV, XML, and executable files.

### Code generation

```text
write a Python program for factorial
create Java code for palindrome
write C++ code to reverse a string
generate javascript code for a todo list
```

Generated Python code is executed automatically and the output is returned in the interface. Zivo also provides actions to open or download generated code files.

### Live information

```text
what is the latest iPhone price in India
what is the current weather in Mumbai
find a current exchange rate
```

## Tech Stack

- React 19
- TypeScript
- Vite
- Web Speech API
- FastAPI
- Python
- Gemini 2.5 Flash
- Gemini Google Search grounding
- Windows shell and browser tools

## Requirements

- Windows
- Python 3.10 or newer
- Node.js and npm
- A Gemini API key
- Google Chrome or another browser with Web Speech API support for voice commands

## Setup

### 1. Clone the project

```powershell
git clone https://github.com/its-aastha/Zivo.git
cd Zivo
```

### 2. Create a Python environment

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install backend dependencies

From the repository root:

```powershell
pip install -r backend/requirements.txt
```

### 4. Configure Gemini

Create a `.env` file in the repository root:

```env
GEMINI_API_KEY=your_api_key_here
```

The backend loads this root `.env` file through `backend/agent/brain.py`.

### 5. Install frontend dependencies

```powershell
cd frontend
npm install
```

## Run Zivo

Open two terminals.

### Start the backend

From the repository root:

```powershell
.venv\Scripts\activate
cd backend
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

The API will be available at `http://127.0.0.1:8000`.

### Start the frontend

From the repository root:

```powershell
cd frontend
npm run dev
```

Open the Vite URL printed in the terminal, usually `http://localhost:5173`.

## API

The backend exposes:

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/` | Confirm that the backend is running |
| `POST` | `/command` | Send a text or voice command |
| `GET` | `/code/{file_id}` | Read a generated code file |
| `GET` | `/code/{file_id}/download` | Download a generated code file |

Example command request:

```json
{
  "command": "open chrome"
}
```

## How It Works

1. The React interface receives a typed or spoken command.
2. The frontend sends it to the FastAPI `/command` endpoint.
3. Zivo first checks the local router for common commands.
4. Gemini handles commands that need AI interpretation.
5. `command_handler.py` routes the result to the matching tool.
6. The interface displays the result and optionally speaks a response.

## Voice Interaction

- Click the microphone button to begin listening.
- Grant microphone access when your browser requests it.
- Zivo sends recognized speech to the backend automatically.
- The microphone display shows listening and processing states.
- Responses are read aloud using browser speech synthesis.
- Voice recognition works best over `localhost` in Chrome or a supported Chromium browser.

## Project Structure

```text
Zivo/
├── backend/
│   ├── agent/
│   │   ├── brain.py              # Gemini command understanding and search
│   │   ├── command_handler.py    # Routes actions to tools
│   │   ├── local_parser.py       # Parses local app and website commands
│   │   └── local_router.py       # Handles common commands locally
│   ├── tools/
│   │   ├── app_finder.py         # Finds Windows applications
│   │   ├── app_tools.py          # Opens desktop applications
│   │   ├── browser_tools.py      # Opens websites
│   │   ├── code_tools.py         # Creates, runs, reads, and downloads code
│   │   ├── file_tools.py         # Creates files and folders
│   │   └── media_tools.py        # Searches Spotify and YouTube
│   ├── utils/
│   ├── main.py                   # FastAPI application
│   └── requirements.txt          # Python dependencies
├── frontend/
│   ├── public/
│   └── src/
│       ├── App.tsx               # Main Zivo interface
│       ├── App.css               # Interface styling
│       ├── api.ts                # Backend API connection
│       └── components/
│           └── VoiceButton.jsx
├── assets/
│   ├── New-UI.png                # Current interface preview
│   └── UI.png                    # Previous interface preview
├── .env                          # Local Gemini API key
└── README.md
```

## Notes

- Application launching is Windows-specific.
- File and folder creation targets Desktop, Documents, and Downloads, with OneDrive-aware locations where available.
- Generated code files are stored temporarily in the system temporary directory.
- Keep your Gemini API key private. Never commit the `.env` file.
- Voice recognition availability depends on browser support and microphone permission.
