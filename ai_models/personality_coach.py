import speech_recognition as sr
import numpy as np
import librosa
from vosk import Model, KaldiRecognizer
import pyaudio
import json

# Load the Vosk model (Ensure the model folder is in the correct location)
model = Model("vosk-model-small-en-us-0.15")
recognizer = KaldiRecognizer(model, 16000)

# 🎤 Function to capture live speech and analyze emotions
def record_speech(duration=5, continuous=False):
    print("\n🎤 Speak now (Press Ctrl+C to stop)...\n")

    mic = pyaudio.PyAudio()
    stream = mic.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=8192)
    stream.start_stream()

    try:
        while True:
            data = stream.read(4096)
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                text = result.get("text", "")

                if text:
                    print(f"\n📝 **Transcribed Text:** {text}\n")
                    analyze_speech(text)  # Analyze and give feedback
                
                if not continuous:
                    break

    except KeyboardInterrupt:
        print("\n⏹️ Stopping recording...")
    finally:
        stream.stop_stream()
        stream.close()
        mic.terminate()

# 🔍 Analyze speech and suggest improvements
def analyze_speech(text):
    if not text:
        print("❌ No speech detected.")
        return
    
def analyze_voice():
    return "Simulated speech transcription for testing."    

    # Emotion detection (Simplified: can be improved with NLP models)
    emotions = {
        "anger": ["angry", "frustrated", "annoyed"],
        "joy": ["happy", "excited", "thrilled"],
        "sadness": ["sad", "depressed", "upset"],
        "confidence": ["certain", "sure", "positive"],
        "nervousness": ["unsure", "hesitant", "nervous"]
    }

    detected_emotion = "neutral"
    for emotion, keywords in emotions.items():
        if any(word in text.lower() for word in keywords):
            detected_emotion = emotion
            break

    print(f"\n🔍 **Detected Speaking Tone:** {detected_emotion.upper()}\n")
    provide_speaking_feedback(detected_emotion, text)

# 📢 Provide specific speaking feedback
def provide_speaking_feedback(emotion, text):
    print("\n🧠 **Speaking Improvement Suggestions:**\n")

    if emotion == "joy":
        print("   ✅ Your tone sounds positive and engaging! Keep it up.")
        print("   🎤 Tip: Vary your pitch slightly for even more engaging speech.")
    
    elif emotion == "anger":
        print("   ⚠️ Your tone might sound too harsh or aggressive.")
        print("   🔹 Try slowing down your speech and using softer intonations.")
    
    elif emotion == "sadness":
        print("   😔 Your tone sounds low-energy or dull.")
        print("   🎤 Try increasing your pitch slightly and adding more variation to sound more engaging.")

    elif emotion == "nervousness":
        print("   😟 You sound a bit nervous or hesitant.")
        print("   🔹 Take deep breaths before speaking and slow down your speech.")
        print("   🎤 Practicing in front of a mirror or recording yourself can help build confidence.")

    elif emotion == "confidence":
        print("   ✅ You sound confident and sure of yourself!")
        print("   🎤 Keep up the steady pace and clear pronunciation.")

    else:
        print("   🎤 Your tone is neutral. Consider adding more expressiveness for engagement.")

    # Additional improvements for specific cases
    if "interview" in text.lower():
        print("\n💼 **Interview Speaking Tips:**")
        print("   ✅ Speak at a steady pace, avoid filler words (um, uh).")
        print("   ✅ Use a strong, clear voice to show confidence.")
        print("   ✅ Take small pauses between points to sound more structured.")

    if "public speaking" in text.lower() or "presentation" in text.lower():
        print("\n📢 **Public Speaking Tips:**")
        print("   ✅ Use voice modulation—avoid monotone speech.")
        print("   ✅ Emphasize key points with slight pauses.")
        print("   ✅ Maintain good pacing and clear pronunciation.")

# 🎯 Main function
def main():
    while True:
        print("\n🔹 Choose an option:")
        print("1️⃣ Record for 5 seconds")
        print("2️⃣ Continuous Recording")
        print("3️⃣ Exit")

        choice = input("Enter your choice (1/2/3): ")

        if choice == "1":
            record_speech(duration=5, continuous=False)
        elif choice == "2":
            record_speech(duration=0, continuous=True)
        elif choice == "3":
            print("👋 Exiting program gracefully. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()