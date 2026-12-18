# PROJECT MEMORY — Universal Ecosystem / Harivya

Last updated: 2026-12-18
Owner: Hari
Status: Active source of truth

## 1. Final Goal

Build the Universal Ecosystem: a global, interconnected ecosystem of AI systems, autonomous agents, human professionals, software products, business divisions, and knowledge networks.

Vennela is the Central Intelligence, Coordination and Execution Platform. Vennela is not the entire ecosystem. It is the AI Chief of Staff and operating system that coordinates it.

Core philosophy:
UNDERSTAND EVERY INDUSTRY. IDENTIFY REAL PROBLEMS. RESEARCH SOLUTIONS. BUILD PRODUCTS. CREATE AI WORKFORCES. CONNECT BUSINESSES. EXPAND GLOBALLY. LEARN CONTINUOUSLY.

## 2. Immediate Goal

Generate income through the portfolio website and client services while building reusable infrastructure for the Universal Ecosystem.

Dual-track rule:
Every meaningful work item must produce:
1. Cash result — client value and income.
2. Ecosystem result — reusable asset, data, workflow, or agent capability.

Time split until income is stable:
- 70–80% portfolio, demos, client acquisition, delivery.
- 20–30% Vennela foundation and reusable automation.

## 3. Standing Operating Principles

- Earn now through client services.
- Capture every lesson, template, and workflow as ecosystem infrastructure.
- Build Vennela to automate what we already do repeatedly.
- Prefer modular monolith first. Extract services only when measured bottlenecks appear.
- Preserve existing code, data, Git history, and project isolation.
- Do not rebuild unless technically justified.
- Consequential actions require human approval: payments, external communication, destructive operations, production deployment, security changes.
- No unrestricted self-modification. Use branches, sandboxes, tests, backups, rollback, and approval.
- Prefer free and open-source tools. Avoid premature cloud spend.
- Distinguish verified facts from assumptions. Do not invent capabilities.
- Do not confuse a roadmap with completed implementation.

## 4. Founder Context

Hardware and environment:
- Mac mini M4 Pro, 24 GB RAM.
- Ollama local AI.
- Python and FastAPI.
- Docker.
- n8n.
- Claude Desktop.
- Perplexity.
- Lovable.
- GitHub repositories.

Existing projects:
1. Hari Personnel AI Assistant.
2. Vennela Mini.
3. Basic Vennela foundation.

Basic Vennela is the first practical foundation of the final Vennela, not a separate product.

## 5. Portfolio Business

Repository: /Users/harishmamidi/Portfolio/harivya-portfolio
Remote: https://github.com/harivyaofficial-droid/harivya-portfolio
Live: https://harivyaofficial-droid.github.io/harivya-portfolio/

Brand: Harivya Digital Solutions.
Offer: professional websites for local businesses, plus maintenance and hosting.

Demo batches:
Batch 1: Gym, Kirana, Chicken Shop, Hotel, Tiffin Shop, Full Restaurant.
Batch 2: Cloth Store, Supermarket E-commerce, Travel.
Batch 3: Insurance, Real Estate, School.

Demo rules:
- Original code, not copied.
- Single self-contained HTML file per demo where practical.
- Mobile responsive.
- Premium visual quality.
- Reusable as client templates.

## 6. Architecture Decisions

- Vennela v1: modular monolith using FastAPI.
- Orchestration: LangGraph for stateful workflows and approvals.
- Local models: Ollama with 7B–14B quantized models.
- Cloud models: used selectively for complex reasoning and coding.
- Database: PostgreSQL with pgvector.
- Automation: n8n.
- Sandbox: Docker.
- Observability: self-hosted Langfuse when needed.
- Memory: Markdown documents plus PostgreSQL vectors.
- Knowledge graph: postponed until relationship queries become a bottleneck.
- Multi-tenant: include tenant ID from day one.
- Agent access: all tools through one Tool Gateway with scoped permissions and audit logs.

## 7. Agent Strategy

Start with three agents:
1. Chief of Staff — plan, route, report.
2. Research Agent — search, verify, summarize, cite.
3. Builder Agent — code, test, document.

Add later: Business Development, Finance, Marketing, Operations, QA, Security, Data.

Each agent requires:
- Role and responsibilities.
- Allowed tools.
- Memory access scope.
- Cost limit.
- Evaluation criteria.
- Escalation and approval rules.

## 8. Roadmap

Phase 0 — Foundation: vision, architecture records, permission model, repo audit.
Phase 1 — Working Vennela: Telugu/English interface, Ollama, FastAPI, basic memory, audit log.
Phase 2 — Intelligence: planner, model router, persistent memory, approval gates.
Phase 3 — Agent workforce: registry, Research and Builder agents, task queue, evaluation.
Phase 4 — Development intelligence: GitHub integration, sandboxed coding, branch-based proposals.
Phase 5 — Client solutions engine: demos, intake, proposals, deployment, maintenance.
Phase 6 — Business ecosystem: divisions, recurring revenue, human contractors.
Phase 7–9 — Enterprise, global expansion, continuous evolution.

## 9. Current Priorities

1. Finish Batch 1 demos.
2. Install and verify all demo folders.
3. Add demo cards to demo-projects.html.
4. Build Client Delivery System: intake, proposal, build, deploy, maintenance.
5. Build first Vennela vertical slice: client lead research → verified brief → proposal draft.

## 10. Communication Preferences

- User speaks Telugu and English mixed (Tenglish).
- Prefer direct, practical instructions.
- Give terminal commands that can be pasted.
- Avoid unnecessary theory.
- Explain trade-offs before recommending.
- Keep the final goal attached to current work.

## 11. How to Use This Memory

At the start of every new session:
1. Read this file completely.
2. Read SESSION_START.md.
3. Check the latest Git log and current priorities.
4. Continue from Current Priorities without re-asking settled questions.

This file is the durable source of truth. Update it whenever a major decision, project, or priority changes.


## 12. Tool Routing Strategy

Goal: maximum quality and speed with the available tools.

| Tool | Best Use | Avoid |
|---|---|---|
| Perplexity | Research, current information, competitor analysis, citations, strategy | Long code generation |
| Claude | Architecture, long-form writing, code review, complex reasoning | Real-time facts |
| ChatGPT Free | Brainstorming, alternate ideas, quick drafts, explanations | Very long context work |
| Local Ollama | Private data, bulk drafts, repetitive transformations, offline work | Hard reasoning, complex coding |
| Lovable | Fast UI prototypes, React apps, landing page experiments | Simple static sites |
| Vennela | Orchestration, memory, task routing, approvals | Doing everything itself |

### Routing Rules

- One primary owner per task. Another tool only as reviewer when risk is high.
- Never ask multiple tools the same question.
- Static business websites use single-file HTML, not Lovable.
- Demo builds use one strong model to keep styling consistent.
- Local models handle repetitive and private work to save cloud limits.
- Free-tier context limits require splitting long documents into chunks.
- Research goes to Perplexity. Execution goes to Claude or local models.

### Default Stack

- Research: Perplexity
- Architecture and complex code: Claude
- Bulk and private work: Ollama local
- UI experiments: Lovable
- Second opinion: ChatGPT Free
- Coordination and memory: Vennela
