## Model router

API formats

- Responses
- Chat completions
- Messages

/openai/v1/ or /anthropic/v1/

Environment Variables

- FOUNDRY_RESOURCE_ENDPOINT - https://<resource>.services.ai.azure.com
- FOUNDRY_PROJECT_ENDPOINT - https://<resource>.services.ai.azure.com/api/projects/<project>
- FOUNDRY_API_KEY
- MODEL_ROUTER_DEPLOYMENT -

## Use Response API

- With model router, it supports streaming, function tools, structured outputs (JSON schema), reasoning effort (reasoning.effort), image input, multi-turn state with previous_response_id and conversation, stored responses (store), background mode (background: true), and built-in tools (web search, file search, code interpreter, and MCP)

Example
import os
from openai import OpenAI

client = OpenAI(
base_url=f"{os.environ['FOUNDRY_RESOURCE_ENDPOINT']}/openai/v1/",
api_key=os.environ["FOUNDRY_API_KEY"],
)

response = client.responses.create(
model="auto",
input="Explain retrieval-augmented generation in two sentences.",
)

print(f"Model: {response.model}")
print(response.output_text)

## Stream a Responses API call

Set stream=True to receive events as the model generates them. The response.completed event carries the full response

## Continue a conversation

- Pass the earlier response's id as previous_response_id

import os
from openai import OpenAI

client = OpenAI(
base_url=f"{os.environ['FOUNDRY_RESOURCE_ENDPOINT']}/openai/v1/",
api_key=os.environ["FOUNDRY_API_KEY"],
)

first = client.responses.create(model="auto", input="Suggest a name for a hiking app.")
second = client.responses.create(
model="auto",
previous_response_id=first.id,
input="Now write a one-line tagline for it.",
)

print(f"Turn 1 model: {first.model}")
print(f"Turn 2 model: {second.model}")
print(second.output_text)

## Use the Chat Completions API

Set stream=True, and read the text from each chunk's delta. The chunks also carry the model field

import os
from openai import OpenAI

client = OpenAI(
base_url=f"{os.environ['FOUNDRY_RESOURCE_ENDPOINT']}/openai/v1/",
api_key=os.environ["FOUNDRY_API_KEY"],
)

stream = client.chat.completions.create(
model="auto",
messages=[{"role": "user", "content": "Name three Seattle landmarks, comma-separated."}],
stream=True,
)

model = None
for chunk in stream:
model = chunk.model or model
if chunk.choices and chunk.choices[0].delta.content:
print(chunk.choices[0].delta.content, end="", flush=True)
print(f"\nModel: {model}")

## Stream a Messages call

- use anthropic sdk's `messages.stream()`

How model router handles parameters

1.  Before it ranks models, model router excludes models that can't serve what your request needs
2.  After it selects a model, model router drops optional parameters that the model doesn't support, and sends the rest of the request. For example, it drops temperature, top_p, presence_penalty, frequency_penalty, logit_bias, logprobs, and stop for reasoning models, and reasoning_effort for non-reasoning models.

To keep every parameter, set routing_config.require_parameters to true (preview) false (default). Model router then checks parameters before ranking, as a filter:

import os
from openai import OpenAI

client = OpenAI(
base_url=f"{os.environ['FOUNDRY_RESOURCE_ENDPOINT']}/openai/v1/",
api_key=os.environ["FOUNDRY_API_KEY"],
)

response = client.responses.create(
model="auto",
input="Is 221 a prime number? Answer yes or no, then give one factor pair if not.",
reasoning={"effort": "low"},
)

print(f"Model: {response.model}")
effort = response.reasoning.effort if response.reasoning else None # Reported by OpenAI reasoning models.
print(f"Reported effort: {effort}")
print(response.output_text)

### Control routing per request

- Send the Foundry-Features: ModelRouterControls=V1Preview header and a routing_config object in the request body.

- routing_config has four fields: mode, models, require_parameters, and session_affinity.
