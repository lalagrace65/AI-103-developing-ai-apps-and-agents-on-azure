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

![ai agent developmemt stack](image.png)

- **AUTHENTICATION** -
  - **Foundry SDK** = Entra ID-first
  - **OpenAI SDK** = API Key or Azure authentication
  - **Foundry Tools SDK** = Azure service authentication through Entra ID and RBAC

- **AGENT CONVERSATIONS** - enable applications to interact with AI through structured, contextual exchanges

**FOUNDRY PROJECTS**
![foundry projects](image-1.png)

**AGENT COMPONENTS**

- **MODELS** - reasoning engine of agent
- **KNOWLEDGE** - provide info and business context
- **TOOLS** - actions an agent can invoke to interact (external system, APIs, functions)
- **MCP TOOLS** - enabling agents to discover and securely use external services
- **WORK IQ** - agents to understand organizational context, people, content, and business processes
- **A2A PROTOCOL** - Agent-to-Agent(A2A) protocol enables different ai agents to communicate, collaborate, share info and coordinate work across systems and platforms
