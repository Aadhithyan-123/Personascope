class DecisionEngine:
    def __init__(self):
        print("🧠 Decision Engine Initialized")

    def make_decision(self, situation, past_experiences):
        print("\n🤖 Analyzing situation...")
        if past_experiences:
            print(f"📜 Using past experiences: {past_experiences}")
            return f"Recommended Action for {situation}: Based on past learnings."
        else:
            return f"Recommended Action for {situation}: Not enough data, explore options."