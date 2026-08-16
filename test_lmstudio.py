from openai import OpenAI

client = OpenAI(
    base_url="http://127.0.0.1:1234/v1",
    api_key="lm-studio",
)

response = client.chat.completions.create(
    model="qwen/qwen3-8b",
    messages=[
        {
            "role": "user",
            "content": """
Translate the following English technical text into Vietnamese.
Return only the translation.

/no_think

The bearing supports the rotating shaft and reduces friction.
"""
        }
    ],
    temperature=0.1,
)

print(response.choices[0].message.content)
