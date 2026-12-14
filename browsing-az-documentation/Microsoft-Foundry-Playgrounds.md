## Microsoft Foundry Playgrounds##

- on-demand, instant chat env for rapid prototyping, API exploration, and technical validation
  **HIGHLIGHTS**
- **AgentOps support** - evaluations and tracing Agents playground
- **Images payground 2.0** - gpt-image-1, gpt-image-2, FLUX.1-Kontext-pro
- **Video playground** - OpenAI Sora-2

**Why use playgrounds before production**

- _accelerate developer velocity_
- _provide clarity quickly_

**Model playground**

- _full control over model behavior e.g OpenAI, DeepSeek,etc_

**Benefits of using model playground**

- _full-stack experimentation and control_ - e.g temperature, top_p, max_tokens
- _built-in safety and governance_
- _comparative and deployable by design_

**What to validate when experimenting in the model playground**

- _Prompt Engineering_ - best output, consistency and accuracy
- _Parameter Sensitivity_ - how does changing temperature, top_p and max-tokens affect response quality? cost requirements?
- _Tool Integration_ - web search grounding improve factual accuracy? code interpreter handle specific data trans needs?
- _Safety Configuration_ - guardraild block adversarial prompts? content safety thresholds work best for requirements?
- _Model Comparison_ -best price-to-performance ratio? latency and token usage
- _Code Export Readiness_ - run correctly? API patterns compatible?

**Video plaground**

- low-friction interface to test prompt structures, assess motion fidelity
- _All model endpoints are integrated with Azure AI Content Safety_

**What to validate when experimenting in video playground**

- _Prompt-to-Motion Translation_
- _Frame Consistency_
- _Scene Control_
- _Length and Timing_
- _Multimodal Input Integration_
- _Post-Processing Needs_
- _Latency and Performance_

**Images playground**

- gpt-image-1, FLUX.1-Kontext-pro, FLUX-1.1-pro
- _Prompt Effectiveness_
- _Stylistic Consistency_
- _Parameter Tuning_
- _Model Comparison_
- _Composition Control_
- _Input Variation_
- _Integration Readiness_

## Azure developer CLI(azd)##

**Developer Journey**
azd ai

- Stage
- Scaffold - initialize hosted agent from a template
- Define - env in azure.yaml
- Develop - write agent logic, add tools using toolbox and test locally
- Deploy - provision infra and deploy to foundry
- Operate - monitor logs, manage ver and automate runs
- Evaluate - measure agent quality and improve prompt

**Agent types**

- azd ai agent

- _Hosted agent_ - application you deploy as surce code or container image. Full control over behavior
- _Prompt agent_ - agent defined entirely through instructions
- _Voice agent_ -

**Config files**

- one azure.yaml
- host value such as azure.ai.project, azure.ai.agent, azure.ai.connection, azure.ai.toolbox, azure.ai.skill, or azure.ai.routine
- azure.ai.agent - use azd ai agent add <service> --file <path> for a file-backed service

**Variable substitution**

- ${VAR_NAME} in azure.yaml
- The placeholder resolves from .azure/<env>/.env at deploy or run time

## What is model router?##

![model router](images/model-router.png)

- _Frontier-leve quality at a lower cost_
- _45 models, and growing_
- _API you already use_
- _Smart about conversations_
- _Built for agents and coding tools_
- _Resilient by default_
- _Uses the capacity you already have_
- _One endpoint, full visibility_
- _Start in minutes with Auto_

## Capabilities of model deployment options

- Deployment experience and billing
- API Authentication
- Content safety
- Network isolation
  ![model deployment](images/model-deployment.png)

## Managed compute

![managed compute](images/managed-compute.png)

## Serverless deployments

- Microsoft hosts the models in a managed infrastructure, which enables API-based access to the model provider's model
  ![serverless deployment](images/serverless-deployment.png)
- types: standard (pay-per-token), provisioned (reserved capacity)
- available serverless deployment types:
  - Global Standard
  - Global Provisioned
  - Global Batch
  - Data Zone Standard
  - Data Zone Provisioned
  - Data Zone Batch
  - Standard
  - Regional Provisioned
  - Developer

- _Embeddings_ - A set of models that can convert text into numerical vector form to facilitate text similarity.
- _Image generation_ - A series of models that can generate original images from natural language.
- _Video generation_ - A model that can generate original video scenes from text instructions.
- _Audio_ - A series of models for speech to text, translation, and text to speech. GPT-4o audio models support either low latency speech in, speech out conversational interactions or audio generation.

## Understand model token limit

## Ways to use model router##

- _Auto_
- _model-router_
- _agents and agent frameworks_
- _coding tools_
- _ai gateway_

- _Quota_ provides the flexibility to actively manage the allocation of rate limits across the deployments within your subscription. Azure assigns quota per subscription, per region, and per model in units of tokens per minute (TPM)

- _Azure OpenAI's quota feature enables assignment of rate limits to your deployments, up-to a global limit called your quota. Quota is assigned to your subscription on a per-region, per-model, per-deployment-type basis in units of Tokens-per-Minute (TPM)_ -_A Requests-Per-Minute (RPM) rate limit is also enforced, whose value is set proportionally to the TPM assignment_
