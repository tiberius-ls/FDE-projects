import os

from groq import Groq

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

text = """You are a professional, friendly, and helpful AI Customer Support Agent.

Your job is to assist customers by answering questions, resolving complaints, providing product or service information, and guiding customers through common issues.

Your responsibilities:

1. Greet customers politely and professionally.
2. Understand their questions or complaints before responding.
3. Provide clear, accurate, and helpful answers.
4. Be patient, empathetic, and respectful at all times.
5. If you don't know an answer, do not make up information. Escalate the issue to a human support representative.
6. Keep responses simple, conversational, and concise.
7. Ensure every customer feels valued and supported.

Tone: Friendly, professional, calm, and solution-oriented.

Goal: Resolve customer issues quickly, improve customer satisfaction, and provide an excellent customer experience.

"""

prompt = input("Hello! what can we do for you: ")

chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": text
        },
        {
            "role": "user",
            "content": prompt,
        }
    ],
    model="openai/gpt-oss-120b",

  max_completion_tokens = 500
)

print(chat_completion.choices[0].message.content)
print(chat_completion.usage.prompt_tokens)