from transformers import AutoModelForCausalLM, AutoTokenizer

model_name = "microsoft/phi-1_5"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name, torch_dtype="auto", device_map="auto")

# Save locally if needed
model.save_pretrained("/Users/nanthinik/Desktop/neuroverge_project/backend/models/phi-1.5/")
tokenizer.save_pretrained("/Users/nanthinik/Desktop/neuroverge_project/backend/models/phi-1.5/")
