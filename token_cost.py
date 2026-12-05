from groq import Groq
from config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)

#change the max_completion according to usage
max_completion_tokens = 5000

prompt = input("Hello! what can we do for you: ")

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": prompt}],
    max_completion_tokens=max_completion_tokens,
    #change temperature according randomness(0-2), 0=> less random, 2=> more random
    temperature = 0.5
)

input_token_price = 0.15 / 1_000_000
output_token_price = 0.6 / 1_000_000

# Extract token usage
input_tokens = response.usage.prompt_tokens
output_tokens = max_completion_tokens
# Calculate cost based on input 
cost = (input_tokens * input_token_price + output_tokens * output_token_price)
print(f"Estimated cost: ${cost}")


print(response.choices[0].message.content)
print(response.usage.prompt_tokens)