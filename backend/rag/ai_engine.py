from openai import OpenAI

client = OpenAI(
 base_url="http://localhost:1234/v1",
 api_key="lm-studio"
)

def ask_llm(prompt):

    res=client.chat.completions.create(
        model="local-model",
        messages=[{"role":"user","content":prompt}],
        stream=False
    )

    return res.choices[0].message.content