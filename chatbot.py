


import os
from google import genai

# The Google GenAI SDK automatically retrieves the GEMINI_API_KEY environment variable if api_key is not specified.
client = genai.Client()

while True:
    message = input("You: ")

    if message.lower() == "bye":
        print("Chatbot: Goodbye!")
        break

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=message
    )

    print("Chatbot:", response.text)