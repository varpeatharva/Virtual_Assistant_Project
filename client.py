from openai import OpenAI

client = OpenAI(
    api_key = "YOUR_API_KEY",
)

completion = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role":"system","content":"You are a virtual assistant, skilled in general task like Alexa and Google Cloud."},
        {"role":"user","content":"what is coding."}
    ]
)

print(completion.choices[0].message)