import ollama


def get_response(messages, system_prompt):
    full_messages = [{"role": "system", "content": system_prompt}] + list(messages)

    try:
        stream = ollama.chat(
            model="gemma4:e4b",
            messages=full_messages,
            stream=True,
        )
    except Exception as e:
        error_msg = str(e).lower()
        if "not found" in error_msg:
            print("Error: Model 'gemma4:e4b' was not found locally. Pull it first with: ollama pull gemma4:e4b")
        else:
            print(f"Error: Could not connect to Ollama. Make sure Ollama is running on your machine. Details: {e}")
        return None

    def _wrap(s):
        try:
            for chunk in s:
                yield chunk.message.content
        except Exception as e:
            error_msg = str(e).lower()
            if "not found" in error_msg:
                print("\nError: Model 'gemma4:e4b' was not found locally. Pull it first with: ollama pull gemma4:e4b")
            else:
                print(f"\nError: Stream was interrupted. Details: {e}")

    return _wrap(stream)
