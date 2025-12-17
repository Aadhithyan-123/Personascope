import os
import queue
import sys
import time
import json
import pyaudio
import numpy as np
import librosa
import nltk
from vosk import Model, KaldiRecognizer

# Define paths
MODEL_PATH = "/Users/nanthinik/Desktop/neuroverge_project/ai_models/vosk-model-small-en-us-0.15"

# Check if model exists
if not os.path.exists(MODEL_PATH):
    raise Exception(f"Vosk model not found at {MODEL_PATH}. Download and extract it first.")

# Initialize Vosk model
model = Model(MODEL_PATH)
recognizer = KaldiRecognizer(model, 16000)

# Initialize audio stream
audio_queue = queue.Queue()
p = pyaudio.PyAudio()
stream = p.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=8000)
stream.start_stream()

def analyze_voice(audio_data, transcription):
    """ Analyzes pitch, intensity, and emotion from voice data """
    
    # Convert audio to numpy array
    audio_array = np.frombuffer(audio_data, dtype=np.int16).astype(np.float32)
    
    # Extract voice features
    pitch = librosa.yin(audio_array, fmin=50, fmax=300)[0]  # Estimate pitch
    intensity = np.max(audio_array) / 32768  # Normalize intensity (0-1)

    # Emotion detection (basic heuristic approach)
    emotions = {
        "angry": ["frustrated", "angry", "annoyed", "furious", "rage"],
        "happy": ["excited", "happy", "joyful", "thrilled"],
        "calm": ["relaxed", "peaceful", "calm", "serene"],
        "sad": ["sad", "depressed", "lonely", "down"],
        "stressed": ["stressed", "overwhelmed", "anxious", "nervous"]
    }
    
    detected_emotion = "Neutral"
    for emotion, words in emotions.items():
        if any(word in transcription.lower() for word in words):
            detected_emotion = emotion
            break

    # Confidence analysis
    confidence = "High" if intensity > 0.6 else "Moderate" if intensity > 0.3 else "Low"

    return pitch, intensity, detected_emotion, confidence

def provide_feedback(emotion, intensity):
    """ Returns stress relief suggestions & mental health tips based on detected emotion """
    feedback = {
        "angry": "Take deep breaths. Try a short walk or listen to calming music.",
        "happy": "Great energy! Keep expressing yourself positively.",
        "calm": "Maintain this peaceful state with mindfulness or meditation.",
        "sad": "Consider journaling or talking to a friend about your feelings.",
        "stressed": "Try progressive muscle relaxation or a quick 5-minute meditation."
    }
    
    general_feedback = "Keep a steady tone and practice mindfulness for better communication."
    
    if emotion in feedback:
        return feedback[emotion]
    else:
        return general_feedback

print("\n🎤 Listening... Speak now.\n")

while True:
    data = stream.read(4000, exception_on_overflow=False)
    
    if recognizer.AcceptWaveform(data):
        result_json = json.loads(recognizer.Result())
        transcription = result_json.get("text", "")

        # Analyze voice properties
        pitch, intensity, emotion, confidence = analyze_voice(data, transcription)

        # Generate feedback
        stress_relief_suggestion = provide_feedback(emotion, intensity)

        # Display results
        print("\n🔍 **Real-Time Voice Analysis Results:**")
        print(f"🎶 Pitch: {pitch:.2f} Hz")
        print(f"📢 Intensity: {intensity * 100:.2f} %")
        print(f"💬 Transcription: {transcription}")
        print(f"🎭 Detected Emotion: {emotion.capitalize()}")
        print(f"✅ Confidence Level: {confidence}")
        print(f"\n💡 **AI-Powered Coaching Feedback:**\n👉 {stress_relief_suggestion}\n")

        # Short pause before listening again
        time.sleep(1)