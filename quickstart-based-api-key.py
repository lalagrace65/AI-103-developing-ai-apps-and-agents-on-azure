import os
from openai import OpenAI

client = OpenAI(
    base_url=f"{os.environ['FOUNDRY_RESOURCE_ENDPOINT']}/openai/v1",
    api_key=os.environ["FOUNDRY_API_KEY"],
)

# response = client.responses.create(
#     model="auto",
#     input="Explain retrieval-augmented generation in two sentences."
# )

completion = client.chat.completions.create(
    model="auto",
    messages=[
        {"role": "system", "content": "Explain retrieval-augmented generation in two sentences."}]
)

# print(f"Model: {response.model}")
# print(response.output_text)

print(f"Model: {completion.model}")
print(completion.choices[0].message.content)
