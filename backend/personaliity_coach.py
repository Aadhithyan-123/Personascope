import os
import json
import torch
import sounddevice as sd
import numpy as np
import speech_recognition as sr
from vosk import Model, KaldiRecognizer
from transformers import pipeline

# Load AI emotion analysis model (Hugging Face Transformers)
emotion_model = pipeline("text-classification", model="SamLowe/roberta-base-go_emotions", top_k=3)
# Load Vosk speech-to-text model
VOSK_MODEL_PATH = "vosk-model-small-en-us-0.15"  # Ensure you have this model downloaded
if not os.path.exists(VOSK_MODEL_PATH):
    print("Downloading Vosk model...")
    os.system(f"wget https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip && unzip vosk-model-small-en-us-0.15.zip")

vosk_model = Model(VOSK_MODEL_PATH)
recognizer = KaldiRecognizer(vosk_model, 16000)
speech_recognizer = sr.Recognizer()

# Record user's voice
def record_audio(duration=5, sample_rate=16000):
    print(f"🎤 Recording for {duration} seconds...")
    with sr.Microphone() as source:
        speech_recognizer.adjust_for_ambient_noise(source, duration=1)  # Noise adjustment
        try:
            audio = speech_recognizer.listen(source, timeout=10, phrase_time_limit=8)
            return audio
        except sr.WaitTimeoutError:
            print("⏳ No speech detected, please try again.")
            return None

# Convert speech to text
def transcribe_audio(audio):
    if audio is None:
        return ""

    try:
        text = speech_recognizer.recognize_google(audio)
        return text.strip()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        print("⚠️ Could not connect to Google Speech Recognition API.")
        return ""

# Analyze voice tone & mental health
def analyze_text(text):
    if not text:
        return {}

    emotions = emotion_model(text)
    detected_emotions = {e['label']: round(e['score'] * 0.8, 2) for e in emotions[0]}  # Normalize scores

    print("\n🔍 **Emotion Analysis:**")
    for emotion, score in detected_emotions.items():
        print(f"   {emotion.capitalize()}: {score:.2f}")

    return detected_emotions

# Provide mental health feedback based on detected emotions
def provide_feedback(emotions):
    print("\n🧠 **Mental Health Insights:**")
    if "sadness" in emotions and emotions["sadness"] > 0.5:
        print("   💙 You seem sad. Try deep breathing or talking to someone you trust.")
    if "anger" in emotions and emotions["anger"] > 0.5:
        print("   🔥 You might be feeling angry. Consider a short walk or mindfulness exercises.")
    if "joy" in emotions and emotions["joy"] > 0.5:
        print("   😊 You seem happy! Keep up the positive energy. Maybe share a moment of gratitude.")
    if "fear" in emotions and emotions["fear"] > 0.5:
        print("   😨 You might be feeling anxious. Try relaxation techniques like meditation.")

# Continuous recording mode
def continuous_recording():
    print("\n🎤 Speak now (Press Ctrl+C to stop)...")
    with sr.Microphone() as source:
        speech_recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            while True:
                print("\n🔊 Listening...")
                audio = speech_recognizer.listen(source, timeout=10, phrase_time_limit=8)
                text = transcribe_audio(audio)

                if text:
                    print(f"\n📝 **Transcribed Text:** {text}")
                    emotions = analyze_text(text)
                    provide_feedback(emotions)
                else:
                    print("❌ No speech detected, please try again.")

        except KeyboardInterrupt:
            print("\n⏹️ Stopping continuous recording...")

# Run the full process with options
def main():
    while True:
        print("\n🔹 Choose an option:")
        print("1️⃣ Record for 5 seconds")
        print("2️⃣ Continuous Recording")
        print("3️⃣ Exit")
        choice = input("Enter your choice (1/2/3): ")

        if choice == "1":
            audio = record_audio()
            text = transcribe_audio(audio)

            if text:
                print(f"\n📝 **Transcribed Text:** {text}")
                emotions = analyze_text(text)
                provide_feedback(emotions)
            else:
                print("❌ No speech detected. Try again.")

        elif choice == "2":
            continuous_recording()

        elif choice == "3":
            print("\n👋 Exiting program. Take care!")
            break

        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")

# Handle keyboard interruptions gracefully
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n⏹️ Exiting program gracefully. Goodbye! 👋")