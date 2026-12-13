# Side Project Sprint: Dec 2026 to Feb 2027

Dec 13, 2026 · @Luke Hecker

## Mission and ground rules

Ship 6 portfolio projects in 11 weeks (Dec 14, 2026 to Feb 28, 2027). Each one adds a new skill layer to a single system, so the result is one strong interview story: an API built, deployed to AWS with Terraform and CI/CD, integrated with an ERP on Azure, run on Kubernetes with monitoring, extended with AI, and secured.

**Target roles:** DevOps / Platform Engineer, Cloud Engineer (AWS + Azure), Integration / ERP Engineer, Forward Deployed / AI Engineer.

**Why one system:** cloud postings ask for AWS and Azure almost equally, and DevOps postings lead with Terraform, infrastructure as code, observability and CI/CD. One connected system covers all of it and shows how the parts fit together, which six unrelated demos can't.

### Ground rules

1. **The ship date doesn't move. Cut scope instead.** Before starting, write the MVP in one sentence. Everything else goes on a v2 list.
2. **Done = it works, it has a README, and the post is written.** It's deployed or demo-able, the README has an architecture diagram and screenshots, and the build-in-public post is up. Then move on.
3. **Each project gets its own chat** in the Claude Project, opened with the starter prompt at the bottom of this doc.
4. **Sunday 20-minute check-in:** on track or not, what gets cut, and one thing learned.
5. **No polishing old projects** until the spare week (Feb 22 to 28).
6. **Everything is code, in Git.** No infrastructure changes made by clicking in the console that aren't also captured in Terraform.

## Timeline

Six projects ship between Dec 20 and Feb 21, followed by a spare week. Each ship date is a hard deadline. Update the Status column as you go.

| # | Project | Start | Ship by | Weeks | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | REST API (FastAPI + Postgres) | Dec 14 | Dec 20, 2026 | 1 | Not started |
| 2 | Ship it on AWS (Docker, Terraform, CI/CD) | Dec 21 | Jan 3, 2027 | 2 | Not started |
| 3 | ERP integration on Azure | Jan 4 | Jan 17, 2027 | 2 | Not started |
| 4 | Kubernetes + observability | Jan 18 | Jan 31, 2027 | 2 | Not started |
| 5 | AI search app on the cloud (RAG) | Feb 1 | Feb 14, 2027 | 2 | Not started |
| 6 | Security hardening sprint (DevSecOps) | Feb 15 | Feb 21, 2027 | 1 | Not started |
| — | Spare week: polish READMEs, diagrams, portfolio | Feb 22 | Feb 28, 2027 | 1 | Not started |

Running the whole time: one build-in-public post per shipped project (LinkedIn or a blog). Holidays fall inside Project 2, which is why it gets two weeks.

## Projects

Each project lists its MVP, the skills it builds, a done checklist and an optional stretch goal. Stretch goals are for the spare week only.

### 1. REST API — Dec 14 to 20

**MVP:** a personal finance API (accounts, transactions, net-worth snapshots) with login, auto-generated docs and tests.

**Skills:** Python, FastAPI, REST design (resources, status codes, pagination), Postgres + SQL schema design, SQLAlchemy/Alembic migrations, JWT auth, OpenAPI/Swagger, pytest, Git branching, running Postgres locally in Docker Compose.

- [ ] CRUD endpoints for 3 resources, with validation
- [ ] JWT login; users only see their own data
- [ ] Database migrations checked into the repo
- [ ] 10+ pytest tests passing
- [ ] README with endpoint list and an example curl request

**Stretch:** rate limiting; a CSV import endpoint.

### 2. Ship it on AWS — Dec 21 to Jan 3

**MVP:** every push to main runs the tests, builds a container and deploys the API to AWS, with all infrastructure defined in Terraform.

**Skills:** Docker (multi-stage builds), GitHub Actions CI/CD, Terraform (providers, state, modules, variables), AWS: IAM, VPC basics, ECR, ECS Fargate or App Runner, RDS Postgres, CloudWatch logs, Secrets Manager; GitHub OIDC to AWS (no long-lived keys); cost control.

- [ ] Budget alert set on day one ($10 threshold)
- [ ] Terraform remote state (S3 + lock)
- [ ] Pipeline: test → build → push → deploy, with a failing test blocking the deploy
- [ ] Public HTTPS URL serving the API
- [ ] `terraform destroy` tears it all down cleanly
- [ ] README with architecture diagram

**Stretch:** separate staging and prod environments; blue/green deploy.

### 3. ERP integration on Azure — Jan 4 to 17

**MVP:** orders from a mock store (or CSV dropped in Blob Storage) flow through an Azure queue into an open-source ERP (Odoo or ERPNext), creating customers, sales orders and invoices, with retries and logging.

**Skills:** ERP concepts (customers, items, sales orders, invoices, order-to-cash), integration patterns (webhooks, queues, retries, idempotency, dead-letter handling), consuming third-party APIs (Odoo XML-RPC/JSON-RPC or ERPNext REST), Azure Functions, Service Bus, Blob Storage, Application Insights, Bicep or Terraform on Azure, Docker Compose for the ERP.

- [ ] ERP running in Docker with sample data
- [ ] Function app triggered by a queue/blob event
- [ ] The same order sent twice creates only one ERP record (idempotency)
- [ ] Failed messages go to a dead-letter queue and can be replayed
- [ ] Azure resources defined as code
- [ ] README: sequence diagram of the order flow

**Stretch:** sync back to your Project 1 API; a Logic Apps version to compare low-code with code.

### 4. Kubernetes + observability — Jan 18 to 31

**MVP:** the API plus a background worker run on Kubernetes, packaged with Helm, with dashboards and one real alert.

**Skills:** Kubernetes (pods, deployments, services, ingress, ConfigMaps, Secrets, probes, scaling), kubectl, Helm charts, local clusters (k3d/kind), managed clusters (AKS or EKS for a few days), Prometheus, Grafana, structured logging, alerting, SRE basics (SLIs/SLOs).

- [ ] Runs locally on k3d/kind with one `helm install`
- [ ] Liveness/readiness probes and autoscaling configured
- [ ] Grafana dashboard: request rate, errors, latency
- [ ] One alert that actually fires when you break something
- [ ] Deployed to AKS or EKS, then torn down
- [ ] README: what broke and how you found it

**Stretch:** GitOps with Argo CD.

### 5. AI search app on the cloud — Feb 1 to 14

**MVP:** ask questions about a document set and get answers with citations, deployed through the Project 2 pipeline, with a scored evaluation set.

**Skills:** LLM APIs (Claude, Azure OpenAI or Bedrock), embeddings, chunking, vector search (Chroma, LanceDB or Azure AI Search), RAG design, prompt design, evals (a test set + scoring), cost and latency tracking.

- [ ] Document set picked and loaded (e.g. docs for a tool you use, or investing material)
- [ ] Answers cite their sources
- [ ] 20-question eval set with a score you track across changes
- [ ] Deployed using your existing pipeline
- [ ] README: before/after eval scores and what improved them

**Stretch:** agent tool-calling that queries your Project 1 API.

### 6. Security hardening sprint — Feb 15 to 21

**MVP:** go back over Projects 2 to 5 and lock them down, with security checks running in the pipeline.

**Skills:** least-privilege IAM / Azure RBAC, secrets management (Key Vault, Secrets Manager), image and dependency scanning (Trivy, Dependabot), IaC scanning (Checkov or tfsec), container security basics, threat modeling basics.

- [ ] No secrets in code or environment files
- [ ] Scans run in CI and fail on high-severity findings
- [ ] IAM roles reviewed and narrowed
- [ ] README: a short security write-up of what you found and fixed

## Skills matrix

By Feb 28 you can put 12 skill areas on a resume, each backed by a public project. ● = main focus, ○ = used again (reinforcement).

| Skill area | P1 | P2 | P3 | P4 | P5 | P6 | Roles that ask for it |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Python | ● | ○ | ● | ○ | ● |  | All |
| REST API design + consuming APIs | ● |  | ● |  | ○ |  | Backend, Integration, Forward Deployed |
| SQL / Postgres | ● | ○ |  |  |  |  | Backend, Data, Integration |
| Docker | ○ | ● | ○ | ○ | ○ | ○ | DevOps, Platform, Cloud |
| CI/CD (GitHub Actions) |  | ● | ○ |  | ○ | ● | DevOps, Platform |
| Terraform / infrastructure as code |  | ● | ● | ○ |  | ○ | DevOps, Cloud |
| AWS |  | ● |  | ○ | ○ | ○ | Cloud, DevOps |
| Azure |  |  | ● | ○ | ○ | ○ | Cloud, Microsoft-shop IT, Integration |
| ERP + integration patterns |  |  | ● |  |  |  | Integration, ERP/Business Systems |
| Kubernetes + Helm |  |  |  | ● |  |  | DevOps, Platform, SRE |
| Observability (logs, metrics, alerts) |  | ○ | ○ | ● | ○ |  | DevOps, SRE |
| AI / LLM engineering (RAG, evals) |  |  |  |  | ● |  | AI Engineer, Forward Deployed |
| Security (IAM, secrets, scanning) | ○ | ○ |  |  |  | ● | DevSecOps, Cloud |
| Technical writing / communication | ○ | ○ | ○ | ○ | ○ | ○ | All |

**Certification overlap:** Projects 2 to 4 cover much of AZ-104 (Azure Administrator) and AWS Solutions Architect – Associate. Project 3 also lines up with AZ-204 (Azure Developer: Functions, Service Bus, App Insights).

## Running the sprint

### Weekly cadence

| Day | What happens |
| --- | --- |
| Sunday | Write the MVP sentence for the coming week; 20-minute check-in on the last one |
| Mon–Thu | Build. Aim for something running end to end by Wednesday, even if it's ugly |
| Friday | Close gaps on the done checklist; cut anything that won't make it |
| Saturday | README, diagram, demo screenshot or GIF, build-in-public post |

### Cost guardrails

- AWS and Azure budget alerts at $10 before creating any resource.
- Prefer free tiers, serverless and local clusters; use managed Kubernetes (AKS/EKS) for 2–3 days at most.
- End every session with `terraform destroy` (or a teardown script) unless something has to stay up.
- Total target spend for the whole sprint: under $50.

### Portfolio outputs

- One GitHub repo per project (or a monorepo with a folder per project), each with a README: problem, architecture diagram, how to run it, what you learned.
- One build-in-public post per project, tagged by skill (AWS, Terraform, Kubernetes...).
- A one-line resume bullet per project, written when it ships, with a number in it (deploy time, tests, eval score, cost).
- Feb 22–28: a portfolio page linking all six, plus a short system overview diagram.

### Claude Project setup

1. Create a Claude Project named **Side Project Sprint**.
2. Add this doc to the Project's knowledge (export it as Markdown or PDF).
3. Start a new chat for each project and paste the starter prompt below, filling in the number.
4. When a project ships, change its Status in the timeline table and add its repo link to the Project.

### Starter prompt for each project chat

```markdown
We're starting Project [#]: [name] from the Side Project Sprint doc in this Project's knowledge.
Ship date: [date]. My MVP sentence: [one sentence].
Help me (1) break the done checklist into daily tasks for this week, (2) set up the repo structure,
and (3) explain each new concept as we hit it, not all up front. Push me to cut scope if I fall behind.
```
