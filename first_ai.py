import os
from google import genai

# Get the key from an environment variable instead of hardcoding it
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("Error: GEMINI_API_KEY environment variable not set.")
    exit()

client = genai.Client(api_key=api_key)

# This list will store the conversation
history = []

print("Type a question (or 'quit' to exit):")
while True:
    question = input("> ")
    if question.lower() in ["quit", "exit"]:
        break
    if not question.strip():
        continue

    # Add the user's new message to history
    history.append({"role": "user", "parts": [{"text": question}]})

    # Try to call the API; if it fails, handle it gracefully
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=history
        )
        answer = response.text
        # Only add the model's reply to history if the call succeeded
        history.append({"role": "model", "parts": [{"text": answer}]})
        print(answer)
        print()
    except Exception as e:
        # Remove the user message we just added, since the call failed
        history.pop()
        print(f"Error talking to the API: {e}")
        print("Please try again.\n")