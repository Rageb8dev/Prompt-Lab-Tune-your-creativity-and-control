from groq_utils import groq_generate
from hf_utils import hf_generate

# Define the input prompt and system instruction
prompt = "Explain space exploration in one simple sentence:"
system_instruction = "You are a concise, technical assistant."

print("=== 1. Generating with Groq Utility ===")
groq_response = groq_generate(
    prompt=prompt,
    system_instruction=system_instruction,
    temperature=0.7
)
print(groq_response)

print("\n=== 2. Generating with Hugging Face Utility ===")
hf_response = hf_generate(
    prompt=prompt,
    temperature=0.7,
    max_new_tokens=50
)
print(hf_response)