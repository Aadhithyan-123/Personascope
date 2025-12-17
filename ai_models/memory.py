import json
import os

class AI_Memory:
    def __init__(self, memory_file="memory.json"):
        self.memory_file = memory_file
        self.memories = self.load_memory()

    def load_memory(self):
        if os.path.exists(self.memory_file):
            with open(self.memory_file, "r") as f:
                return json.load(f)
        return []

    def store_memory(self, thought):
        self.memories.append(thought)
        with open(self.memory_file, "w") as f:
            json.dump(self.memories, f)
        print("\n✅ Thought Stored in Memory!")

    def display_memory(self):
        print("\n📜 Past Experiences & Preferences:")
        for idx, memory in enumerate(self.memories, 1):
            print(f"{idx}. {memory}")