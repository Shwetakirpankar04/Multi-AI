from groq import Groq



chat_completion = client.chat.completions.create(
    messages=[
        {"role": "user", "content": "Explain artificial intelligence simply"}
    ],
    model="llama3-70b-8192"
)
print(chat_completion.choices[0].message.content)
