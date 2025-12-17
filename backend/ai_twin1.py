import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from sentence_transformers import SentenceTransformer
import json
import os
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

# ✅ Initialize Sentiment Analyzer
nltk.download("vader_lexicon")
sentiment_analyzer = SentimentIntensityAnalyzer()

# ✅ Detect device (Use MPS if available)
device = torch.device("mps") if torch.backends.mps.is_available() else torch.device("cpu")
print(f"🚀 Using device: {device}")

# ✅ Load AI Model (Using Phi-1.5)
model_name = "/Users/nanthinik/Desktop/neuroverge_project/backend/models/phi-1_5"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name, torch_dtype=torch.float16, device_map={"": device})
model.to(device)  # ✅ Move model to MPS

# ✅ Memory Storage
MEMORY_FILE = "ai_twin_memory.json"

# ✅ Load Memory (Fixed JSON handling)
if os.path.exists(MEMORY_FILE):
    with open(MEMORY_FILE, "r") as f:
        try:
            memory = json.load(f)
        except json.JSONDecodeError:
            memory = {}  # Handle corrupted JSON files
else:
    memory = {}

# ✅ Embedding Model for Personalized Responses
embedder = SentenceTransformer("all-MiniLM-L6-v2")

def save_memory():
    """Save user memory to a file."""
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)

def analyze_emotion(text):
    """Analyze the sentiment of the user's text."""
    scores = sentiment_analyzer.polarity_scores(text)
    if scores["compound"] >= 0.05:
        return "positive"
    elif scores["compound"] <= -0.05:
        return "negative"
    else:
        return "neutral"

def predict_suggestions(user_id, text):
    """Suggest improvements based on past interactions."""
    if user_id in memory:
        history = memory[user_id].get("messages", [])
        filtered_history = [msg for msg in history if len(msg) > 2]
        
        if len(filtered_history) > 3:
            last_few = " ".join(filtered_history[-3:])
            suggestion_prompt = f"""
            User past messages: {last_few}
            Current message: {text}
            Provide a **clear and helpful** suggestion for better communication.
            """

            # ✅ Tokenize and move to MPS
            inputs = tokenizer(suggestion_prompt, return_tensors="pt").to(device)
            
            # ✅ Generate AI suggestion
            outputs = model.generate(**inputs, max_length=50, do_sample=True, temperature=0.7, top_p=0.9)
            return tokenizer.decode(outputs[0], skip_special_tokens=True).strip()
    
    return "Try adding more details to express yourself clearly!"

def clean_response(ai_text):
    """Remove unnecessary text from AI response (Fixing repetition issues)."""
    ai_text = ai_text.replace("User", "").strip()
    ai_text = ai_text.replace("AI Twin:", "").strip()
    
    # Remove if AI starts with a copied user input
    ai_text = ai_text.split("\n")[0]  

    # Ensure AI generates meaningful responses
    if len(ai_text) < 10:
        return "That's great! Tell me more about it."
    
    return ai_text

def ai_twin_response(user_id, user_input):
    """Generate a personalized AI Twin response."""

    # ✅ Ensure user memory exists
    if user_id not in memory:
        memory[user_id] = {"name": "User", "messages": []}
    
    # ✅ Store only meaningful messages in memory
    if len(user_input.strip()) > 2:
        memory[user_id]["messages"].append(user_input)

    # ✅ Emotion Detection
    emotion = analyze_emotion(user_input)

    # ✅ **SPECIAL HANDLING FOR SIMPLE GREETINGS**
    greetings = ["hi", "hello", "hey", "hola", "howdy"]
    if user_input.lower().strip() in greetings:
        return {
            "response": "Hey there! How's your day going? 😊",
            "emotion": "positive",
            "suggestion": "Ask me anything, and I'll be happy to help!"
        }

    # ✅ Only use the last 3 meaningful messages for better context
    meaningful_messages = [msg for msg in memory[user_id]["messages"] if len(msg) > 2]
    chat_history = "\n".join(meaningful_messages[-3:]) 

    # ✅ Improved Prompt Format (Fixes Assumptions & Incomplete Responses)
    input_text = f"""
    The following is a conversation between a human (User) and an AI assistant (AI Twin). 
    The AI Twin is friendly, helpful, and engaging. It responds **only** to the user's input without making assumptions.

    {chat_history}
    User: {user_input}
    AI Twin:"""

    # ✅ Generate AI response (Ensuring full replies)
    inputs = tokenizer(input_text, return_tensors="pt").to(device)
    outputs = model.generate(**inputs, max_length=1500, do_sample=True, temperature=0.7, top_p=0.9)

    # ✅ Ensure proper response formatting & sentence completion
    ai_response = tokenizer.decode(outputs[0], skip_special_tokens=True)

    # ✅ Clean AI response to fix repetition issues
    ai_response = clean_response(ai_response)

    # ✅ Personalized Suggestions
    suggestion = predict_suggestions(user_id, user_input)

    # ✅ Save memory
    save_memory()

    return {"response": ai_response, "emotion": emotion, "suggestion": suggestion}

# ✅ **Chatbot Loop (Fully Fixed)**
print("\n🤖 AI Twin: Hello! I'm your AI Twin. Let's talk! (Type 'exit' to end)\n")

user_id = "default_user"  # Static user for now
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("🤖 AI Twin: Goodbye! Have a great day! 👋")
        break
    
    response_data = ai_twin_response(user_id, user_input)
    print(f"🤖 AI Twin ({response_data['emotion']}): {response_data['response']}")
    print(f"💡 Suggestion: {response_data['suggestion']}\n")