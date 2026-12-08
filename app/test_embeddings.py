
from google import genai
from app.config import GOOGLE_API_KEY

client = genai.Client(
    api_key=GOOGLE_API_KEY
)

print("Available embedding models:\n")

for model in client.models.list():

    if "embed" in model.name.lower():

        print(model.name)
