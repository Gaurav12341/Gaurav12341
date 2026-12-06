<a href="https://portfolio.gaurav-raj.in/">
  <img src="./assets/hero.svg" width="100%" alt="Gaurav Raj, Backend & AI Engineer at Honeywell. Healthcare platform services across 50+ hospital networks, plus AI agents. Open to Backend, AI and Full-stack roles in Bengaluru, Hyderabad or remote from India." />
</a>

<p align="center">
  <a href="https://portfolio.gaurav-raj.in/"><img src="https://img.shields.io/badge/Portfolio-portfolio.gaurav--raj.in-2DD4A3?style=for-the-badge&labelColor=0B0D13&logo=vercel&logoColor=white" alt="Portfolio" title="Portfolio" /></a>
  <a href="https://www.linkedin.com/in/gaurav-raj-405a96237/"><img src="https://img.shields.io/badge/LinkedIn-Gaurav%20Raj-9D90FF?style=for-the-badge&labelColor=0B0D13&logo=linkedin&logoColor=white" alt="LinkedIn" title="LinkedIn" /></a>
  <a href="mailto:graj.work2706@gmail.com"><img src="https://img.shields.io/badge/Email-graj.work2706-F5B454?style=for-the-badge&labelColor=0B0D13&logo=gmail&logoColor=white" alt="Email" title="Email" /></a>
  <a href="https://portfolio.gaurav-raj.in/resume.pdf"><img src="https://img.shields.io/badge/R%C3%A9sum%C3%A9-PDF-E8EAF0?style=for-the-badge&labelColor=0B0D13&logo=readdotcv&logoColor=white" alt="Résumé (PDF)" title="Résumé (PDF)" /></a>
</p>

<br />

## About

I'm a backend engineer at **Honeywell** in Bengaluru, with 2+ years full-time plus a 7-month internship. I work on a healthcare nurse-call platform: **15+ .NET 8 microservices** running on-prem across **50+ hospital networks**, where a slow alert is a patient-safety problem rather than a UX one.

I built and own four of those services: the **API Gateway, User/Org Management, the Rules Engine and Clinical Notifications**. I'm also the de facto first responder across the dashboard, backend and installer. On top of that base I build AI that does real work: an agentic RAG assistant that **150+ field engineers** use, and a 4-agent SDLC workflow that other teams have adopted.

<table>
  <tr>
    <td width="50%" valign="top">
      <b>Day to day</b><br />
      <sub>
      Design docs and releases for my 4 services<br />
      Mentoring 2–3 junior engineers<br />
      Interview panel for 3 university-hire rounds (SE-1, AI-1)<br />
      Production Docker / Kubernetes on Azure and GCP
      </sub>
    </td>
    <td width="50%" valign="top">
      <b>Background</b><br />
      <sub>
      B.Tech CSE (Software Engineering), SRM IST, 2020–24<br />
      CGPA <b>9.44 / 10</b><br />
      Six Sigma Green Belt<br />
      Based in Bengaluru, India
      </sub>
    </td>
  </tr>
</table>

## What I'm looking for

<table>
  <tr><td width="150"><b>Roles, in order</b></td><td><b>1 · Backend:</b> Software Engineer II / SDE-2 · Backend · Platform<br /><b>2 · AI:</b> AI Engineer · GenAI · Forward Deployed Engineer<br /><b>3 · Full-stack:</b> Product Engineer · Full-stack</td></tr>
  <tr><td><b>Where</b></td><td>Bengaluru or Hyderabad (onsite or hybrid) · Remote from India</td></tr>
  <tr><td><b>Best fit</b></td><td>Product companies: SaaS, fintech, AI-native, dev-tools and infra</td></tr>
  <tr><td><b>What I bring</b></td><td>Distributed services in C#/.NET 8 and Python, with Kafka, gRPC, GraphQL, PostgreSQL, Redis and Kubernetes, plus RAG, agents and MCP in production</td></tr>
</table>

If that sounds like your team, **[message me on LinkedIn](https://www.linkedin.com/in/gaurav-raj-405a96237/)** or **[email me](mailto:graj.work2706@gmail.com)**.

## Impact

<img src="./assets/impact.svg" width="100%" alt="Impact in numbers: dashboard API 20 s to 2 s; deployment time cut 67%; about 40% fewer failed alert deliveries; patient-safety alerts within 3 s; 150+ field engineers on my RAG agent; 60+ test cases and 24 stories from one release with a 4-agent workflow." />

<details>
<summary><b>The stories behind the numbers</b> (problem → decision → impact)</summary>
<br />

- **Slow dashboard, 20 s → 2 s.** A dashboard API over 50K records took 20 s. I traced it to N+1 queries, unpaginated fetches and connection-pool exhaustion, then fixed it with indexes, GraphQL pagination, Redis caching and async calls.
- **Kafka alert delivery, ~40% fewer failures.** Messages were lost or duplicated during consumer rebalances and deploys. I switched to manual offset commits and idempotent handlers, and made rolling updates zero-downtime.
- **Patient-safety alerts in ≤ 3 s.** Alerts reach web and mobile within 3 s in the worst case, over gRPC between services and SignalR push to devices. Routing and escalation are configurable per site and ward in the Rules Engine.
- **Installer, 2 h → 40 min (−67%).** I'm the sole owner of the .NET 8 installer: prerequisite checks, resumable stages and auto-recovery. It's used at 50+ sites.
- **Agentic RAG assistant for 150+ field engineers.** It calls health endpoints and searches logs and docs to suggest fixes, which cuts escalations to developers. It runs in the cloud and air-gapped (Vertex AI / Gemini, Ollama 7B–32B, pgvector, FAISS) and answers in under 5 s.
- **Agentic SDLC workflow.** Four AI agents take work from requirements to QA, using GitHub Copilot, Atlassian Rovo and Jira MCP. One release produced 24 stories and 60+ test cases (~$6K saved), and multiple teams adopted it.
- **Security.** I introduced and automated Keycloak SSO (Bronze award), plus OAuth2/JWT at the gateway, 3-role RBAC and per-user rate limits. There have been zero unauthorized-access incidents to date.
- **MongoDB → PostgreSQL.** I designed the data layer (schemas plus factory-pattern data access) for the first 3 services, and it became the standard for all 15+.
- **CI/CD.** I piloted the pipeline as part of a team effort. Release cycles halved, manual effort fell 60%, and it saves ~80 engineering hours a month.
- **Internship: AKS load test.** At 10K concurrent users and 1M requests (Locust), HPA/VPA tuning took the error rate from 36% to 3%. It earned the Dashing Debut award.

</details>

## What I work on

<img src="./assets/architecture.svg" width="100%" alt="Architecture of the healthcare platform: a React dashboard calls my API Gateway (OAuth2, JWT, RBAC, rate limiting, Keycloak SSO) over REST and GraphQL. The gateway calls services over gRPC: User/Org Management, Rules Engine and Clinical Notifications, which I own, plus 11+ others. Services share events on Kafka and store data in PostgreSQL and Redis. Alerts reach mobile through SignalR within 3 s." />

## Projects

<a href="https://github.com/Gaurav12341/vigilAI">
  <img src="./assets/vigil.svg" width="100%" alt="Vigil: a polyglot AI on-call engineer for Kubernetes and Kafka. It detects, investigates, proposes, waits for human approval, applies and verifies. Built with a .NET orchestrator, LangGraph RCA agent, MCP server with 18 tools, A2A, LiteLLM and a Next.js console. In progress, phase 4 of 10." />
</a>

<a href="https://github.com/Gaurav12341/SupportRAG">
  <img src="./assets/supportrag.svg" width="100%" alt="SupportRAG: a citation-grounded troubleshooting copilot. Hybrid BM25 plus dense retrieval, RRF, access filter and claim check. 78.9% holdout accuracy and 12 of 12 unanswerable questions refused." />
</a>

<p>
  <a href="https://drive.google.com/file/d/1jP8aibHNtsCZzJIvEJXkRS-EFfrQNf46/view?usp=sharing"><img src="https://img.shields.io/badge/SupportRAG-watch%20the%2094s%20demo-2DD4A3?style=flat-square&labelColor=0B0D13&logo=googledrive&logoColor=white" alt="Watch the SupportRAG demo video" title="Watch the SupportRAG demo video" /></a>
  <a href="https://github.com/Gaurav12341/vigilAI"><img src="https://img.shields.io/badge/Vigil-progress%20%26%20phases-9D90FF?style=flat-square&labelColor=0B0D13&logo=github&logoColor=white" alt="Vigil progress" title="Vigil progress" /></a>
</p>

<table>
  <tr>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/Gaurav12341/CityPulse-AI">CityPulse AI</a></h4>
      A municipal assistant that classifies citizen complaints, routes them to departments with SLA and escalation, and answers service questions from official docs with citations.<br /><br />
      <code>FastAPI</code> <code>Vertex AI Gemini</code> <code>FAISS</code> <code>Cloud Run</code><br /><br />
      <a href="https://citypulse-ai-553620546392.us-central1.run.app">Live app ↗</a>
    </td>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/Gaurav12341/PortfolioV2">Portfolio</a></h4>
      My portfolio: a scroll-driven story with GSAP and Motion, plus a gyro-reactive standee on phones, tuned on real iPhones.<br /><br />
      <code>Next.js 15</code> <code>React 19</code> <code>TypeScript</code> <code>Tailwind 4</code> <code>GSAP</code><br /><br />
      <a href="https://portfolio.gaurav-raj.in/">portfolio.gaurav-raj.in ↗</a>
    </td>
  </tr>
</table>

## Tech stack

**Backend and messaging**<br />
<img src="https://skillicons.dev/icons?i=cs&theme=dark" width="44" height="44" title="C#" alt="C#" />
<img src="https://skillicons.dev/icons?i=dotnet&theme=dark" width="44" height="44" title=".NET 8" alt=".NET 8" />
<img src="https://skillicons.dev/icons?i=py&theme=dark" width="44" height="44" title="Python" alt="Python" />
<img src="https://skillicons.dev/icons?i=fastapi&theme=dark" width="44" height="44" title="FastAPI" alt="FastAPI" />
<img src="https://skillicons.dev/icons?i=nodejs&theme=dark" width="44" height="44" title="Node.js" alt="Node.js" />
<img src="https://skillicons.dev/icons?i=ts&theme=dark" width="44" height="44" title="TypeScript" alt="TypeScript" />
<img src="https://skillicons.dev/icons?i=graphql&theme=dark" width="44" height="44" title="GraphQL" alt="GraphQL" />
<img src="https://skillicons.dev/icons?i=kafka&theme=dark" width="44" height="44" title="Apache Kafka" alt="Apache Kafka" />
<br /><sub>plus gRPC · SignalR · REST · Keycloak / OAuth2 / JWT</sub>

**Data**<br />
<img src="https://skillicons.dev/icons?i=postgres&theme=dark" width="44" height="44" title="PostgreSQL" alt="PostgreSQL" />
<img src="https://skillicons.dev/icons?i=redis&theme=dark" width="44" height="44" title="Redis" alt="Redis" />
<img src="https://skillicons.dev/icons?i=mongodb&theme=dark" width="44" height="44" title="MongoDB" alt="MongoDB" />
<br /><sub>plus pgvector · FAISS · Qdrant</sub>

**AI engineering**<br />
<img src="https://img.shields.io/badge/RAG-hybrid%20retrieval-2DD4A3?style=flat-square&labelColor=0B0D13" alt="RAG" title="RAG" />
<img src="https://img.shields.io/badge/Agents-tool%20calling-2DD4A3?style=flat-square&labelColor=0B0D13" alt="Agents" title="Agents" />
<img src="https://img.shields.io/badge/MCP-servers%20%26%20clients-9D90FF?style=flat-square&labelColor=0B0D13&logo=modelcontextprotocol&logoColor=white" alt="MCP" title="MCP" />
<img src="https://img.shields.io/badge/LangGraph-agents-9D90FF?style=flat-square&labelColor=0B0D13&logo=langchain&logoColor=white" alt="LangGraph" title="LangGraph" />
<img src="https://img.shields.io/badge/Vertex%20AI-Gemini-F5B454?style=flat-square&labelColor=0B0D13&logo=googlegemini&logoColor=white" alt="Vertex AI Gemini" title="Vertex AI Gemini" />
<img src="https://img.shields.io/badge/Ollama-air--gapped%20LLMs-F5B454?style=flat-square&labelColor=0B0D13&logo=ollama&logoColor=white" alt="Ollama" title="Ollama" />
<img src="https://img.shields.io/badge/Qdrant-vector%20search-E8EAF0?style=flat-square&labelColor=0B0D13&logo=qdrant&logoColor=white" alt="Qdrant" title="Qdrant" />
<img src="https://img.shields.io/badge/LiteLLM%20%C2%B7%20A2A-multi--agent-E8EAF0?style=flat-square&labelColor=0B0D13" alt="LiteLLM and A2A" title="LiteLLM and A2A" />

**Cloud and DevOps**<br />
<img src="https://skillicons.dev/icons?i=docker&theme=dark" width="44" height="44" title="Docker" alt="Docker" />
<img src="https://skillicons.dev/icons?i=kubernetes&theme=dark" width="44" height="44" title="Kubernetes" alt="Kubernetes" />
<img src="https://skillicons.dev/icons?i=azure&theme=dark" width="44" height="44" title="Azure (AKS)" alt="Azure (AKS)" />
<img src="https://skillicons.dev/icons?i=gcp&theme=dark" width="44" height="44" title="Google Cloud" alt="Google Cloud" />
<img src="https://skillicons.dev/icons?i=githubactions&theme=dark" width="44" height="44" title="GitHub Actions" alt="GitHub Actions" />
<img src="https://skillicons.dev/icons?i=prometheus&theme=dark" width="44" height="44" title="Prometheus" alt="Prometheus" />
<img src="https://skillicons.dev/icons?i=grafana&theme=dark" width="44" height="44" title="Grafana" alt="Grafana" />
<img src="https://skillicons.dev/icons?i=linux&theme=dark" width="44" height="44" title="Linux" alt="Linux" />
<br /><sub>AKS · HPA / VPA · Cloud Run · Locust load testing</sub>

**Frontend**<br />
<img src="https://skillicons.dev/icons?i=react&theme=dark" width="44" height="44" title="React" alt="React" />
<img src="https://skillicons.dev/icons?i=redux&theme=dark" width="44" height="44" title="Redux" alt="Redux" />
<img src="https://skillicons.dev/icons?i=nextjs&theme=dark" width="44" height="44" title="Next.js" alt="Next.js" />
<img src="https://skillicons.dev/icons?i=tailwind&theme=dark" width="44" height="44" title="Tailwind CSS" alt="Tailwind CSS" />

## Recognition

<table>
  <tr><td width="150"><b>Honeywell</b></td><td>Top Performer of the Month · Bronze award (Keycloak SSO) · Win Together award · Dashing Debut award (internship)</td></tr>
  <tr><td><b>Certifications</b></td><td>Six Sigma Green Belt · Anthropic Academy: <i>Claude Code in Action</i>, <i>MCP Advanced Topics</i>, <i>Human-Agent Teams</i></td></tr>
  <tr><td><b>Hackathons</b></td><td>Google Cohort Hackathon</td></tr>
</table>

## Activity

<img src="./assets/contributions.svg" width="100%" alt="GitHub contribution calendar for the last 12 months, with a scan line sweeping across active days." />

<br /><br />

<a href="https://www.linkedin.com/in/gaurav-raj-405a96237/">
  <img src="./assets/footer.svg" width="100%" alt="Let's build something that stays up. Bengaluru, open to Backend, AI and Full-stack roles." />
</a>
