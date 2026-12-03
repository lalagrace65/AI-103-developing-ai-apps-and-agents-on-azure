## AI-103 Study Guide

- **Microsoft Foundry** - formerly `Azure AI Foundry`
  - unified AI development platform that enables orgs to build, customize, evaluate, and deploy AI models and agent-based solutions in governed env.
  - provides tools for model selection, prompt engineering, grounding(RAG), evaluation, safety controls, and lifecycle management.
- **Microsoft Agent framework?**
  - Microsoft's code-first dev framework for building intelligent AI agents.
  - It provides SDKs, workflows, orchestration patterns, tool integrations, memory, and multi-agent capabilities that developers can use to create agentic applications

---

| Foundry Portal                                                           | Visual Studio Code                                                                      |
| ------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- |
| low-code experience                                                      | build agents using code and SDKs (Python, C#, JavaScript)                               |
| configure models, instructions, knowledge, and tools directly in browser | develop custom agent workflows, tools, and integrations using familiar developer tools  |
| test, evaluate, and iterate on agents without writing application code   | use source control, debugging, and CI/CD practices throughout the development lifecycle |
| Ideal for rapid prototyping and business-focused AI solutions            | ideal for enterprise-grade, solutions requiring maximum flexibility and customization   |
| quick prototyping                                                        | developer-centric workflows                                                             |
| visual configuration                                                     | version control integration                                                             |
| centralized management                                                   | rapid iteration                                                                         |
| team collaboration                                                       | code-first development                                                                  |
| resource oversight                                                       | local development                                                                       |

- **FOUNDRY SDKS** - help you build agents
- **OPENAI SDKS** - help you interact with models
- **FOUNDRY TOOLS SDKS** - help you integrate specialized ai services
- **Foundry Toolkit extension** - directly into Visual Studio Code

![ai agent developmemt stack](images/agent-stack.png)

- **AUTHENTICATION** -
  - **Foundry SDK** = Entra ID-first
  - **OpenAI SDK** = API Key or Azure authentication
  - **Foundry Tools SDK** = Azure service authentication through Entra ID and RBAC

- **AGENT CONVERSATIONS** - enable applications to interact with AI through structured, contextual exchanges

**FOUNDRY PROJECTS**
![foundry projects](images/foundry-projects.png)

**AGENT COMPONENTS**

- **MODELS** - reasoning engine of agent
- **KNOWLEDGE** - provide info and business context (RAG)
- **TOOLS** - actions an agent can invoke to interact (external system, APIs, functions)
- **MCP TOOLS** - enabling agents to discover and securely use external services (capabilities)
- **WORK IQ** - agents to understand organizational context, people, content, and business processes
- **A2A PROTOCOL** - Agent-to-Agent(A2A) protocol enables different ai agents to communicate, collaborate, share info and coordinate work across systems and platforms

- **AGENT ORCHESTRATION** - process of coordinating multiple specialized tools, capabilities, and AI agents to work together

**5 types of orchestration**

1. **SEQUENTIAL** - execute one after another in a fixed order
2. **CONCURRENT** - non-linear pattern which multiple agents run simultsneously, either on same subtask or independent subtask. Conflicts or overlaps are resolved through merging or voting.
3. **HAND-OFF** - relay-style orchestration pattern where control explicitly transfers from one agent to another based on rules, triggers, or decisions. Orchestrator only oversees transitions
4. **GROUP CHAT** - multi-agent paradigm where agents comunicate in a shared conversational space, contributing to same dialogue.
5. **MAGENTIC** - magentic manager selects which agent should act next based on evolving task context. Agents contribute iteratively. The manager synthesizes the final answer.

**WORKFLOWS** - structured framework for coordinating agents, tools, and business processes to accomplish complex tasks through a series of defined steps

**MODELS**

- foundry provides access to 11,600+ models
  **MODEL CRITERIA**
  ![model criteria](images/model-criteria.png)
  **MODEL DEPLOYMENT TYPES**
  ![model-deployment-types](images/model-deployment-types.png)

**MULTIMODAL MODELS** - capable of understanding and processing multiple types of data (text, images, audio, video)

**MODEL ROUTING** - agents dynamically select best model for a request, balancing performance, cost, and capability requirements

**EVALUATIONS**
