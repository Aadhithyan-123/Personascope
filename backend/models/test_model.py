from transformers import AutoModelForCausalLM, AutoTokenizer

# Define model path
MODEL_PATH = "/Users/nanthinik/Desktop/neuroverge_project/backend/models/phi-1_5"

# Load tokenizer and model
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForCausalLM.from_pretrained(MODEL_PATH)

# Test the model
input_text = "What is the future of AI?"
input_ids = tokenizer.encode(input_text, return_tensors="pt")

# Generate response
output = model.generate(input_ids, max_length=100)
response = tokenizer.decode(output[0], skip_special_tokens=True)

print("\n🤖 Model Output:", response)