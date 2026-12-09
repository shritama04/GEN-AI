
import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

# Find .env in the GenAi folder
env_path = Path(__file__).resolve().parent.parent / ".env"

print("Env file exists:", env_path.exists())

# Load the variables
load_dotenv(dotenv_path=env_path, override=True)

# Check without revealing the key
api_key = os.getenv("OPENAI_API_KEY")
print("API key loaded:", bool(api_key))

# Create the client only if the key exists
if api_key:
    client = OpenAI(api_key=api_key)
    print("OpenAI client created successfully!")
else:
    print("API key is missing. Check the OPENAI_API_KEY line in .env")
