import os
from anthropic import AnthropicFoundry
from azure.identity import DefaultAzureCredential, get_bearer_token_provider

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://ai.azure.com/.default"
)
client = AnthropicFoundry(
    azure_ad_token_provider=token_provider,
    base_url=f"{os.environ['FOUNDRY_RESOURCE_ENDPOINT']}/anthropic",
)

message = client.messages.create(
    model="auto",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Summarize the benefits of unit tests."}],
)
print(f"Model: {message.model}")
