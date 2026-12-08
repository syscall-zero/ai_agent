import os

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("AI_API_KEY")
if api_key == None:
	raise RuntimeError("[!] Load the AI API Key inside the .env and start the program again.")


client = OpenAI(
	base_url = "https://openrouter.ai/api/v1",
	api_key = api_key,
)

response = client.chat.completions.create(
	model="openrouter/free",
	messages=[
		{
			"role": "user",
			"content": "Still hate AI."
		}
	],
)

print(response.choices[0].message.content)
