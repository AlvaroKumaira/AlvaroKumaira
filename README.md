<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg">
  <img src="./assets/header-light.svg" width="100%" alt="Álvaro Kumaira, software engineer and tech lead. A career shown as a code diff: in 2017, five years in a law firm; from 2023, AI agents, DevSecOps and integrations.">
</picture>
</p>

I'm a software engineer and tech lead in Belo Horizonte, Brazil. I build AI agents that work on real business systems, and I run the cloud infrastructure that keeps software secure in production.

Before software, I spent five years in a law firm. That is where I learned to work out what happened from incomplete information, which is also how I debug production.

### What I do

- **AI agents.** I build agents that triage support tickets, answer questions from live data and assist people over WhatsApp. I write the tools they call, limit what each user can reach through them, and test their answers against results computed outside the model.
- **DevSecOps.** I define AWS infrastructure as code, build the pipelines that deploy it, and take care of hardening, code and dependency security, monitoring and incident response.
- **Integrations.** I connect products to CRMs and ERPs over REST, webhooks and OAuth 2.0, and fix what breaks in production, from race conditions to slow queries.

### Selected projects

Most of my code lives in private repositories, so here is what it does.

**AI assistant for business data**<br>
A chat inside a Windows desktop app for stock, quotes, purchasing and reports. It answers from live data, returns charts and spreadsheets, and only gets the tools that the signed-in user has permission to use.<br>
`Python` `FastAPI` `React` `Electron` `SQL Server`

**WhatsApp fleet agent**<br>
Answers questions about a fleet of machines from telemetry data, understands voice messages, and sends scheduled summaries and critical alerts.<br>
`TypeScript` `Node.js` `AI SDK` `Fastify` `SQLite`

**AWS platform, DevSecOps**<br>
I design, secure and monitor the AWS infrastructure of a platform being built to run a whole company: customer service, purchasing, supply and finance in one system. It is all infrastructure as code: changes go through pull requests, and the pipeline applies one only if AWS reports exactly the changes that were declared. Deploys use short-lived credentials, so the pipeline stores no AWS keys.<br>
`AWS` `CloudFormation` `ECS Fargate` `API Gateway` `Cognito` `GitHub Actions`

### Tools I use

- **AI:** AI SDK, tool calling, evals, RAG with pgvector, Whisper
- **Cloud and security:** AWS (ECS, Lambda, API Gateway, Cognito, RDS), CloudFormation, GitHub Actions, OIDC
- **Back end:** TypeScript, Node.js, Python, FastAPI
- **Data:** PostgreSQL, SQL Server, pandas
- **Front end:** React, Next.js, Electron

### Activity

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/activity-dark.svg">
  <img src="./assets/activity-light.svg" width="100%" alt="Bar chart of my GitHub contributions per week over the last year, updated daily.">
</picture>
</p>

### Get in touch

The best way to reach me is [LinkedIn](https://www.linkedin.com/in/alvaro-kumaira-/), in Portuguese or English.
