# print("hello world")
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")

print("AI Key Loaded:", api_key)


# Create a virtual enviornment to download the rrelevant package only for certain projects
