
import os
from google import genai

# Read API key from environment
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Send a test request
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Reply with: Gemini API connection successful."
)

# Display response
print(response.text)
