import torch
import nltk
import numpy as np
from transformers import pipeline, AutoModelForSequenceClassification, AutoTokenizer
from nltk.sentiment import SentimentIntensityAnalyzer
import time
import textstat

# Download NLTK resources
nltk.download("vader_lexicon")

# Load sentiment analyzer
sia = SentimentIntensityAnalyzer()

# Load deep learning emotion model
model_name = "bhadresh-savani/distilbert-base-uncased-emotion"
try:
    emotion_model = pipeline("text-classification", model=model_name, top_k=True)
except:
    print("🔴 Model not found. Downloading...")
    AutoModelForSequenceClassification.from_pretrained(model_name).save_pretrained("~/.cache/huggingface/transformers/")
    AutoTokenizer.from_pretrained(model_name).save_pretrained("~/.cache/huggingface/transformers/")
    emotion_model = pipeline("text-classification", model=model_name, top_k=True)

# Thought Pattern & Bias Analysis
def analyze_thought_patterns(text):
    """Identifies cognitive biases, thinking distortions, and repetitive thought patterns."""
    
    biases = {
        "overgeneralization": ["always", "never", "everyone", "nobody"],
        "catastrophizing": ["worst", "disaster", "ruined", "terrible"],
        "self-blame": ["my fault", "I'm useless", "I'm a failure"],
        "black-and-white thinking": ["good/bad", "success/failure", "right/wrong"]
    }
    
    detected_biases = []
    for bias, keywords in biases.items():
        if any(word in text.lower() for word in keywords):
            detected_biases.append(bias.capitalize())

    return detected_biases if detected_biases else ["Balanced Thinking"]

# Writing Style Analysis
def analyze_writing_style(text):
    """Analyzes sentence complexity, readability, and emotional depth."""
    
    readability_score = textstat.flesch_reading_ease(text)
    sentence_complexity = textstat.syllable_count(text)
    
    complexity_level = "Simple" if readability_score > 70 else "Moderate" if readability_score > 50 else "Complex"
    return complexity_level, readability_score, sentence_complexity

# Improvement Suggestions (Real-Time)
def real_time_improvement(dominant_emotion):
    """Provides real-time improvement exercises based on detected emotions."""
    
    suggestions = {
        "joy": [
            "🎯 Tip: Maintain balance by setting realistic goals. Over-optimism can lead to blind spots.",
            "📌 Exercise: Practice gratitude journaling to sustain happiness."
        ],
        "anger": [
            "🧘 Tip: Take deep breaths and pause before reacting. This prevents impulsive decisions.",
            "📌 Exercise: Try the '4-7-8' breathing technique (inhale 4 sec, hold 7 sec, exhale 8 sec)."
        ],
        "sadness": [
            "🌞 Tip: Engage in mood-lifting activities like a short walk in nature or listening to upbeat music.",
            "📌 Exercise: Write down 3 things you’re grateful for. This rewires the brain for positivity."
        ],
        "fear": [
            "💡 Tip: Challenge negative thoughts with logic. Ask yourself: 'What’s the worst that could happen?'",
            "📌 Exercise: Visualize a past success to boost confidence in uncertain situations."
        ],
        "surprise": [
            "🚀 Tip: Channel curiosity into structured learning. Prioritize execution over endless ideas.",
            "📌 Exercise: Set a 10-minute timer and write down actionable steps for one creative idea."
        ]
    }

    if dominant_emotion in suggestions:
        for tip in suggestions[dominant_emotion]:
            print(tip)
            time.sleep(2)  # Simulate real-time interaction
    else:
        print("🔹 Maintain balance and self-awareness. Seek constructive feedback.")

# Main Analysis Function
def analyze_text(text):
    """Performs deep emotion analysis, sentiment scoring, thought pattern detection, and real-time improvement coaching."""
    
    # Sentiment Analysis
    sentiment_score = sia.polarity_scores(text)["compound"]
    sentiment_label = "Positive" if sentiment_score > 0.3 else "Negative" if sentiment_score < -0.3 else "Neutral"

    # Emotion Analysis (Deep Learning)
    emotions = emotion_model(text)
    
    # Extract emotion scores
    emotion_results = {e["label"]: e["score"] for e in emotions[0]}
    
    # Detect Micro-Expressions (Subtle Mixed Emotions)
    sorted_emotions = sorted(emotion_results.items(), key=lambda x: x[1], reverse=True)
    dominant_emotion = sorted_emotions[0][0]
    emotion_confidence = sorted_emotions[0][1]

    # Secondary emotion if present
    if len(sorted_emotions) > 1 and sorted_emotions[1][1] > 0.1:
        secondary_emotion = sorted_emotions[1][0]
    else:
        secondary_emotion = None

    # Thought Pattern Analysis
    thought_patterns = analyze_thought_patterns(text)

    # Writing Style Analysis
    complexity_level, readability_score, sentence_complexity = analyze_writing_style(text)

    # Display Results
    print("\n🔹 **Personality & Emotion Analysis** 🔹")
    print(f"Emotion: {dominant_emotion.capitalize()} (Confidence: {emotion_confidence:.2f})")
    if secondary_emotion:
        print(f"Secondary Emotion: {secondary_emotion.capitalize()} (Confidence: {emotion_results[secondary_emotion]:.2f})")
    print(f"Sentiment: {sentiment_label} (Score: {sentiment_score:.2f})")

    print("\n🔹 **Cognitive Thought Patterns** 🔹")
    print(f"Detected Biases: {', '.join(thought_patterns)}")

    print("\n🔹 **Writing Style Analysis** 🔹")
    print(f"Complexity Level: {complexity_level}")
    print(f"Readability Score: {readability_score:.2f}")
    print(f"Sentence Complexity: {sentence_complexity} syllables")

    # Real-Time Coaching
    print("\n🔹 **Real-Time Improvement Suggestions** 🔹")
    real_time_improvement(dominant_emotion)

# Accept user input
if __name__ == "__main__":
    while True:
        user_text = input("\nEnter text for real-time analysis (or type 'exit' to stop): ")
        if user_text.lower() == "exit":
            break
        analyze_text(user_text)