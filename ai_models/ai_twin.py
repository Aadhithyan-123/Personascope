import torch
import numpy as np
import faiss
import whisper
import sounddevice as sd
import librosa
import json
import gymnasium as gym
from pydub import AudioSegment
from transformers import AutoModelForCausalLM, AutoTokenizer
from sentence_transformers import SentenceTransformer

# ✅ Load AI Model
model_name = "mosaicml/mpt-7b-instruct"
device = "cuda" if torch.cuda.is_available() else "cpu"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name, torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32, device_map="auto")

# ✅ Load Embedding Model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# ✅ Initialize FAISS Memory (384-D for MiniLM embeddings)
memory_index = faiss.IndexFlatL2(384)
memory_data = []

# ✅ Load Memory from File
memory_file = "ai_twin_memory.json"
try:
    with open(memory_file, "r") as f:
        memory_data = json.load(f)
        if memory_data:
            embeddings = np.array([embedding_model.encode(m["input"]) for m in memory_data], dtype=np.float32)
            memory_index.add(embeddings)  # Restore FAISS index
except FileNotFoundError:
    memory_data = []

def save_memory():
    with open(memory_file, "w") as f:
        json.dump(memory_data, f)

# ✅ Store Memory
def store_memory(user_input, ai_response):
    embedding = embedding_model.encode(user_input).astype(np.float32).reshape(1, -1)
    memory_index.add(embedding)
    memory_data.append({"input": user_input, "response": ai_response})
    save_memory()

# ✅ Retrieve Memory
def retrieve_memory(query):
    query_embedding = embedding_model.encode(query).astype(np.float32).reshape(1, -1)
    if memory_index.ntotal == 0:
        return None  # No memory yet
    D, I = memory_index.search(query_embedding, 1)
    if I[0][0] != -1 and D[0][0] < 0.5:  # Only retrieve if similarity is high
        return memory_data[I[0][0]]["response"]
    return None

# ✅ Thought Simulation (Cognitive Reasoning)
def simulate_thoughts(query):
    reasoning_prompts = [
        f"Analyze the deeper meaning of: {query}",
        f"What could be a strategic response to: {query}?",
        f"If given a choice, what actions should be taken regarding: {query}?"
    ]
    thoughts = []
    for prompt in reasoning_prompts:
        inputs = tokenizer(prompt, return_tensors="pt").to(device)
        output = model.generate(**inputs, max_length=100)
        thoughts.append(tokenizer.decode(output[0], skip_special_tokens=True))
    return thoughts

# ✅ Reinforcement Learning Environment (Decision-Making)
class AITwinEnv(gym.Env):
    def __init__(self):
        super(AITwinEnv, self).__init__()
        self.action_space = gym.spaces.Discrete(3)  # 3 Actions: Positive, Neutral, Negative
        self.observation_space = gym.spaces.Box(low=-1, high=1, shape=(3,), dtype=np.float32)

    def step(self, action):
        reward = {0: 1, 1: 0, 2: -1}[action]  # Positive (1), Neutral (0), Negative (-1)
        return np.random.uniform(-1, 1, size=(3,)), reward, False, {}

    def reset(self):
        return np.random.uniform(-1, 1, size=(3,))

ai_env = AITwinEnv()

# ✅ Real-Time Voice Analysis
whisper_model = whisper.load_model("small")

def record_audio(duration=5, sample_rate=16000):
    print("🎤 Recording voice...")
    audio = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype=np.float32)
    sd.wait()
    return audio.flatten()

def analyze_voice():
    audio = record_audio()
    audio_path = "recorded_audio.wav"
    librosa.output.write_wav(audio_path, audio, sr=16000)
    
    # 🔍 Transcription
    result = whisper_model.transcribe(audio_path)
    text = result["text"]
    
    # 🎭 Simple Emotion Analysis (Pitch-based)
    y, sr = librosa.load(audio_path, sr=16000)
    pitch = librosa.yin(y, 50, 300)
    avg_pitch = np.nanmean(pitch)  # Handle NaN values
    
    emotion = "Neutral"
    if avg_pitch > 200:
        emotion = "Excited"
    elif avg_pitch < 100:
        emotion = "Calm"
    
    print(f"🎙 Transcribed Text: {text}")
    print(f"🔍 Emotion Detected: {emotion}")
    return text, emotion

# ✅ AI Twin Chat Function
def chat():
    print("🤖 AI Twin: Hello! I'm your AI Twin. Let's talk! Type 'voice' to use speech recognition or 'exit' to quit.")
    
    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("👋 Goodbye!")
            break
        elif user_input.lower() == "voice":
            user_input, emotion = analyze_voice()
            print(f"🤖 AI Twin: (Voice Recognized) {user_input} | Emotion: {emotion}")

        # 🔍 Check Memory
        memory_response = retrieve_memory(user_input)
        if memory_response:
            print(f"🤖 AI Twin: (Memory) {memory_response}")
            continue

        # 🧠 Thought Simulation
        thoughts = simulate_thoughts(user_input)
        print(f"🧠 AI Twin Thinking: {thoughts}")

        # 🔥 Generate Response
        inputs = tokenizer(user_input, return_tensors="pt").to(device)
        output = model.generate(**inputs, max_length=150)
        ai_response = tokenizer.decode(output[0], skip_special_tokens=True)

        print(f"🤖 AI Twin: {ai_response}")
        store_memory(user_input, ai_response)

chat()