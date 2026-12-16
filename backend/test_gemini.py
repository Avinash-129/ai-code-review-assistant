import os
from dotenv import load_dotenv
from google import genai

# Load the API key from the .env file
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Check whether the API key exists
if not api_key:
    raise ValueError("GEMINI_API_KEY was not found. Check your .env file.")

# Create a Gemini client
client = genai.Client(api_key=api_key)

# Send a simple test prompt
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Hello! Introduce yourself in one sentence."
)

# Display Gemini's response
print("Gemini response:")
print(response.text)

# Close the connection
client.close()