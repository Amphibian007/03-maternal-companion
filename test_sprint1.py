import sys
from ollama_client import get_response
from prompt_builder import build_system_prompt

profile = {
    "name": "Nadia",
    "age": 28,
    "weeks_pregnant": 24,
    "pregnancy_number": 2,
    "country": "Bangladesh",
    "conditions": "mild anemia",
    "pregnancy_type": "single",
}

print("=== System Prompt ===")
system_prompt = build_system_prompt(profile)
print(system_prompt)

print("\n=== Sending message to Ollama ===\n")

messages = [{"role": "user", "content": "What should I eat this week?"}]
stream = get_response(messages, system_prompt)

if stream is None:
    print("Ollama connection failed")
    sys.exit(1)

for chunk in stream:
    print(chunk, end="", flush=True)

print()
print("Done")
