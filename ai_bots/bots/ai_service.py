from openai import OpenAI

client = OpenAI(
    api_key="sk-gWSUA6a9GOQNQEAccmwe5A",
    base_url="https://api.futurexailab.com"
)

def get_ai_answer(question):
    response = client.chat.completions.create(
        model="gpt-4.1-nano",
        messages=[{"role": "user", "content": question}]
    )
    return response.choices[0].message.content
