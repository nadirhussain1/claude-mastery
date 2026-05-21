import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()
message = client.messages.create(
    model="claude-haiku-4-5",
    max_tokens=256,
    messages=[{"role": "user", "content": "What is a Python list comprehension"}],
)

response_text = message.content[0].text

print(response_text)
