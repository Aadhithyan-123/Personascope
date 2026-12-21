# Personascope

Personascope is an experimental AI platform for exploring personality, emotion, communication, and career signals through text, images, voice, and conversational interaction.

The project combines a Flask API with a Next.js-style React frontend and several standalone Python AI experiments. Its modules cover text emotion analysis, facial-expression analysis, voice and speech analysis, career/skills prediction, a conversational AI twin, and network intrusion detection.

> **Prototype status:** Personascope is an active research and demonstration project. Some modules download models, use local machine-specific paths, and are not yet fully integrated. Review the [Known limitations](#known-limitations) section before running or deploying it.

## Features

- **Text analysis:** sentiment, emotion, thought-pattern, readability, and writing-style analysis
- **Image analysis:** facial detection and emotion-based communication feedback
- **Voice analysis:** speech transcription and emotion/mental-health-oriented feedback
- **Career prediction:** maps entered skills or interests to a role from a predefined job database
- **AI Twin:** conversational responses with sentiment awareness and persistent user-message memory
- **Network intrusion experiment:** live packet capture and autoencoder-based anomaly detection
- **Standalone AI experiments:** additional modules for decision-making, memory, pitch, and speech-rate analysis

## Project structure

```text
Personascope/
├── backend/
│   ├── app.py                  # Flask API entry point
│   ├── text_analysis.py        # Text sentiment and emotion analysis
│   ├── im.py                   # Image and facial-emotion analysis
│   ├── personaliity_coach.py   # Voice transcription and emotion feedback
│   ├── job.py                  # Career and skills prediction
│   └── ai_twin1.py             # AI Twin conversational prototype
├── frontend/
│   ├── pages/                  # React/Next.js-style feature pages
│   ├── components/             # Navigation components
│   └── styles/                 # CSS modules and page styles
├── ai_models/                  # Standalone model and analysis experiments
├── intrusion.py                # Network anomaly-detection prototype
├── ai_twin_memory.json         # Local AI Twin memory data
└── captured_image.jpg          # Example or most recently captured image
```

## Requirements

- Python 3.10 or later
- Node.js 18 or later
- A browser with access to the frontend
- Internet access for Hugging Face and speech-model downloads
- Webcam and/or microphone for camera and voice features

Some modules require hardware acceleration libraries or operating-system audio support. TensorFlow, PyTorch, OpenCV, audio, and network dependencies may require additional platform-specific setup.

## Backend setup

From the repository root:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install flask flask-cors torch transformers nltk textstat \
  speechrecognition sounddevice librosa pydub deepface mediapipe opencv-python \
  faiss-cpu sentence-transformers vosk numpy scapy tensorflow gymnasium \
  openai-whisper
python app.py
```

The Flask API listens on `http://127.0.0.1:10000`.

Download or cache requirements may be performed automatically by individual modules. The Vosk English speech model is also present as a ZIP file in the repository.

## Frontend setup

The frontend pages are stored under `frontend/pages/` and use Axios. The repository currently has an empty `frontend/package.json`, so install and initialize Next.js dependencies before starting it:

```bash
cd frontend
npm install next react react-dom axios
npm run dev
```

Add the standard Next.js scripts to `package.json` if they are not present:

```json
{
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start"
  }
}
```

The frontend is configured to call `http://127.0.0.1:10000` unless its Axios URLs are changed.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/` | API health/status response |
| `POST` | `/analyze_text` | Analyze text JSON with a `text` field |
| `POST` | `/analyze_image` | Upload an image as `multipart/form-data` with the `image` field |
| `POST` | `/analyze_voice` | Upload audio as `multipart/form-data` with the `audio` field |
| `POST` | `/predict_job` | Predict a role from JSON containing `skills` |
| `POST` | `/ai_twin` | Send a chat JSON object containing `message` |

Example text request:

```bash
curl -X POST http://127.0.0.1:10000/analyze_text \
  -H "Content-Type: application/json" \
  -d '{"text":"I feel motivated and ready to try something new."}'
```

## Standalone modules

Some experiments run directly instead of through the Flask API:

```bash
python ai_models/personality_coach.py
python ai_models/voice_analysis.py
python ai_models/job1.py
python ai_models/ai_twin.py
python intrusion.py
```

Each module may prompt for terminal input and may download or load local models on first use.

## Known limitations

- This is a prototype, not a medical, psychological, hiring, or security system. AI-generated personality and emotion outputs can be biased or inaccurate.
- Several modules contain machine-specific absolute model paths that must be replaced with paths valid on the current machine.
- Voice and image features require appropriate webcam, microphone, OS, and browser permissions.
- Backend function names and frontend integration are still being aligned. In particular, verify the exported function names and API response shapes before relying on the API pages.
- The repository includes generated media, memory, model, and database artifacts. They should not be treated as reproducible source data.
- Large model artifacts and runtime caches can require substantial disk and memory resources.

## Privacy and safety

Personascope processes sensitive text, facial, and voice data. Use sample or consented data when testing. Do not upload confidential information to third-party model services without reviewing their data policies.

The app's emotion and personality features are intended for experimentation and self-reflection, not clinical diagnosis or high-impact decision-making.

## Contributing

Contributions are welcome. Good first improvements include:

- adding pinned dependency and package manifests
- replacing machine-specific model paths with environment variables
- aligning backend module interfaces with the Flask routes
- adding validation and automated tests
- improving privacy controls and AI output transparency
- adding a deployment configuration

When contributing, please preserve the prototype's separation between standalone experiments and the web API.
