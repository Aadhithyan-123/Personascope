import numpy as np
import sounddevice as sd
import parselmouth  # Advanced pitch detection (Praat)
import librosa  # Audio analysis
import librosa.display
import webrtcvad  # Voice activity detection
import torch
import speech_recognition as sr  # Google Speech-to-Text
from transformers import pipeline  # AI-powered emotion detection

# Load the AI model for emotion detection
emotion_analyzer = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base")

# Real-time audio parameters
SAMPLE_RATE = 44100  # High quality
DURATION = 3  # Seconds
CHANNELS = 1  # Mono

# Voice Activity Detection (VAD) to filter silence
vad = webrtcvad.Vad()
vad.set_mode(3)  # Higher = more sensitive (0-3)


def record_audio(duration=3, sample_rate=44100):
    """Records audio for a given duration."""
    print("🎤 Listening... Speak now.")
    audio = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype=np.float32)
    sd.wait()
    return np.squeeze(audio)


def detect_pitch(audio, sample_rate):
    """Detects fundamental pitch frequency using Praat (Parselmouth)."""
    snd = parselmouth.Sound(audio, sampling_frequency=sample_rate)
    pitch = snd.to_pitch()
    pitch_values = pitch.selected_array['frequency']
    pitch_values = pitch_values[pitch_values > 0]  # Remove zero values (silence)
    if len(pitch_values) > 0:
        avg_pitch = np.mean(pitch_values)
        return round(avg_pitch, 2)
    return 0.0


def analyze_intensity(audio):
    """Analyzes intensity level (loudness)."""
    return round(np.mean(np.abs(audio)) * 100, 2)  # Convert to percentage


def analyze_speech_rate(audio, sample_rate):
    """Calculates speech rate based on detected syllables."""
    energy = np.abs(librosa.feature.rms(y=audio)).mean()
    syllables = librosa.onset.onset_detect(y=audio, sr=sample_rate)
    return len(syllables) / DURATION  # Words per second


def transcribe_speech(audio, sample_rate):
    """Converts speech to text using SpeechRecognition (Google API)."""
    recognizer = sr.Recognizer()
    
    # Convert NumPy array to audio data
    audio = (audio * 32767).astype(np.int16)  # Convert float32 to int16
    audio_data = sr.AudioData(audio.tobytes(), sample_rate, 2)

    try:
        text = recognizer.recognize_google(audio_data)
        return text
    except sr.UnknownValueError:
        return "❌ Speech not recognized"
    except sr.RequestError:
        return "❌ Could not request results from Google Speech API"


def analyze_emotion(transcribed_text):
    """Uses AI to analyze the emotional tone of speech."""
    if not transcribed_text.strip() or "❌" in transcribed_text:
        return "Neutral"
    
    result = emotion_analyzer(transcribed_text)
    return result[0]['label']


def give_feedback(pitch, intensity, speech_rate, emotion):
    """Provides AI-powered feedback based on detected voice traits."""
    feedback = []

    # Pitch analysis
    if pitch < 85:
        feedback.append("⚠️ Your pitch is quite low. Try raising your voice slightly for a more confident tone.")
    elif pitch > 250:
        feedback.append("⚠️ Your pitch is quite high. Lowering it slightly may sound more authoritative.")

    # Intensity (loudness)
    if intensity < 10:
        feedback.append("🔊 You are speaking very softly. Increase your volume for better clarity.")
    elif intensity > 80:
        feedback.append("🔇 Your voice is quite loud. Lowering it slightly might sound more natural.")

    # Speech rate
    if speech_rate < 2:
        feedback.append("🗣️ You are speaking quite slowly. Try to increase your speech rate slightly.")
    elif speech_rate > 6:
        feedback.append("⚡ You are speaking very fast. Slow down to make your speech clearer.")

    # Emotion feedback
    if emotion in ["Sadness", "Anger"]:
        feedback.append(f"💡 Your speech conveys {emotion}. Try adjusting your tone to sound more engaging.")

    return feedback if feedback else ["✅ Your voice is well-balanced!"]


# Main function to analyze real-time speech
def main():
    audio = record_audio(DURATION, SAMPLE_RATE)
    pitch = detect_pitch(audio, SAMPLE_RATE)
    intensity = analyze_intensity(audio)
    speech_rate = analyze_speech_rate(audio, SAMPLE_RATE)
    transcribed_text = transcribe_speech(audio, SAMPLE_RATE)
    emotion = analyze_emotion(transcribed_text)

    print("\n🔍 **Real-Time Voice Analysis Results:**")
    print(f"🎶 Pitch: {pitch} Hz")
    print(f"📢 Intensity: {intensity} %")
    print(f"🗣️ Speech Rate: {speech_rate:.2f} words/sec")
    print(f"💬 Transcription: {transcribed_text}")
    print(f"🎭 Detected Emotion: {emotion}")

    feedback = give_feedback(pitch, intensity, speech_rate, emotion)
    print("\n💡 **AI-Powered Coaching Feedback:**")
    for tip in feedback:
        print(f"👉 {tip}")


if __name__ == "__main__":
    main()