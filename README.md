# 🎵 MelodyAI — AI Music Generator

MelodyAI is an AI-powered music generation web application that creates instrumental music based on a user's selected mood, genre, tempo (BPM), and duration. It connects to ACE Music Studio AI through Gradio Client to transform music descriptions and settings into generated audio.

## ✨ Features

- 🎭 Mood-based music creation
- 🎼 Multiple music genres
- 🎚️ Adjustable BPM (tempo)
- ⏱️ Custom music duration
- 🤖 AI-powered music generation
- ▶️ Audio playback within the application
- 📥 Download generated music
- 🔄 Generate new compositions

## 🎭 Supported Moods

- Happy
- Sad
- Relaxed
- Energetic
- Dreamy

## 🎼 Supported Genres

- Classical
- Ambient
- Electronic
- Jazz
- Cinematic

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| Gradio Client | Connecting to the external AI model |
| ACE Music Studio AI | Music generation |
| HTML | Web page structure |
| CSS | UI styling |
| JavaScript | Frontend interactions |

## ⚙️ How It Works

1. Select a mood and music genre.
2. Adjust the BPM and duration.
3. MelodyAI creates a descriptive music prompt from the selected settings.
4. The prompt is sent to ACE Music Studio AI using Gradio Client.
5. The AI generates instrumental music.
6. The generated audio is returned to MelodyAI.
7. Listen to or download the generated composition.

## 🚀 Installation

### Prerequisites

- Python
- Git

### 1. Clone the repository

```bash
git clone https://github.com/kundana-sree-y/MelodyAI.git
```

### 2. Navigate to the project directory

```bash
cd MelodyAI
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in your browser

```text
http://127.0.0.1:5000
```

## 🧠 AI Integration

MelodyAI uses ACE Music Studio AI through Gradio Client to generate instrumental compositions from text prompts and user-selected music settings.

The application depends on an external Hugging Face Space. Its availability, generation speed, and usage limits may vary.

## 🎯 Project Objective

The objective of MelodyAI is to explore AI-powered music generation through a web-based application, combining Python backend development, frontend design, prompt construction, and external AI model integration.

## 👩‍💻 Developer

**Kundana Sree**

GitHub: [kundana-sree-y](https://github.com/kundana-sree-y)

---

*Created with Python, Flask and AI music generation.*
