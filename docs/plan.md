# TallyHub roadmap: Dec 2026 to Feb 2027

TallyHub is one system built in six layers, each shipped as its own project:

1. A personal finance REST API.
2. Deployment of that API to AWS with Terraform and CI/CD.
3. An ERP integration on Azure.
4. Kubernetes with monitoring.
5. An AI search app.
6. A security hardening pass.

Each layer builds on the ones before it.

## Ground rules

1. **Ship dates don't move. Cut scope instead.** Each project starts with a one-sentence MVP, and anything else goes on that project's v2 list.
2. **Done means it works and is documented.** The project is deployed or runnable with one command, and its README has an architecture diagram and screenshots.
3. **Earlier layers only get fixes** until the buffer week (Feb 22 to 28).
4. **Everything is code, in Git.** No infrastructure change is made in a cloud console without also being captured in Terraform or Bicep.

## Timeline

| # | Project | Start | Ship by | Weeks | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | REST API (FastAPI + Postgres) | Dec 14 | Dec 20, 2026 | 1 | In progress |
| 2 | Ship it on AWS (Docker, Terraform, CI/CD) | Dec 21 | Jan 3, 2027 | 2 | Not started |
| 3 | ERP integration on Azure | Jan 4 | Jan 17, 2027 | 2 | Not started |
| 4 | Kubernetes + observability | Jan 18 | Jan 31, 2027 | 2 | Not started |
| 5 | AI search app on the cloud (RAG) | Feb 1 | Feb 14, 2027 | 2 | Not started |
| 6 | Security hardening (DevSecOps) | Feb 15 | Feb 21, 2027 | 1 | Not started |
| — | Buffer week: documentation, diagrams, fixes | Feb 22 | Feb 28, 2027 | 1 | Not started |

Project 2 gets two weeks because it spans the holidays.

## Projects

Each project lists its MVP, the main technologies, a done checklist and an optional stretch goal. Stretch goals are only for the buffer week.

### 1. REST API: Dec 14 to 20

**MVP:** a personal finance API (accounts, transactions, net-worth snapshots) with login, auto-generated docs and tests.

**Tech:**
- Python and FastAPI.
- REST design: resources, status codes, pagination.
- Postgres, with SQLAlchemy and Alembic for migrations.
- JWT auth and OpenAPI docs.
- pytest.
- Docker Compose for local Postgres.

- [ ] CRUD endpoints for 3 resources, with validation
- [ ] JWT login; users only see their own data
- [ ] Database migrations checked into the repo
- [ ] 10+ pytest tests passing
- [ ] README with endpoint list and an example curl request

**Stretch:** rate limiting; a CSV import endpoint.

### 2. Ship it on AWS: Dec 21 to Jan 3

**MVP:** every push to main runs the tests, builds a container and deploys the API to AWS, with all infrastructure defined in Terraform.

**Tech:**
- Docker multi-stage builds and GitHub Actions.
- Terraform: providers, remote state, modules, variables.
- AWS:
  - IAM and VPC basics
  - ECR
  - ECS Fargate or App Runner
  - RDS Postgres
  - CloudWatch logs
  - Secrets Manager
- GitHub OIDC to AWS, so there are no long-lived keys.
- Cost controls.

- [ ] Budget alert set on day one ($10 threshold)
- [ ] Terraform remote state (S3 + lock)
- [ ] Pipeline: test → build → push → deploy, with a failing test blocking the deploy
- [ ] Public HTTPS URL serving the API
- [ ] `terraform destroy` tears it all down cleanly
- [ ] README with architecture diagram

**Stretch:** separate staging and prod environments; blue/green deploy.

### 3. ERP integration on Azure: Jan 4 to 17

**MVP:** orders from a mock store (or CSV files dropped in Blob Storage) flow through an Azure queue into an open-source ERP (Odoo or ERPNext). The flow creates customers, sales orders and invoices, with retries and logging.

**Tech:**
- ERP concepts: customers, items, sales orders, invoices, order-to-cash.
- Integration patterns: webhooks, queues, retries, idempotency, dead-letter handling.
- The Odoo XML-RPC/JSON-RPC API or the ERPNext REST API.
- Azure:
  - Functions
  - Service Bus
  - Blob Storage
  - Application Insights
- Bicep or Terraform on Azure.
- Docker Compose to run the ERP.

- [ ] ERP running in Docker with sample data
- [ ] Function app triggered by a queue/blob event
- [ ] The same order sent twice creates only one ERP record (idempotency)
- [ ] Failed messages go to a dead-letter queue and can be replayed
- [ ] Azure resources defined as code
- [ ] README: sequence diagram of the order flow

**Stretch:** sync orders back to the Project 1 API; a Logic Apps version to compare low-code with code.

### 4. Kubernetes + observability: Jan 18 to 31

**MVP:** the API plus a background worker run on Kubernetes, packaged with Helm, with dashboards and one real alert.

**Tech:**
- Kubernetes: deployments, services, ingress, ConfigMaps, Secrets, probes, autoscaling.
- Helm.
- Local clusters (k3d or kind), plus AKS or EKS for a few days.
- Prometheus and Grafana.
- Structured logging and alerting.
- SLIs and SLOs.

- [ ] Runs locally on k3d/kind with one `helm install`
- [ ] Liveness/readiness probes and autoscaling configured
- [ ] Grafana dashboard: request rate, errors, latency
- [ ] One alert that fires when a failure is injected
- [ ] Deployed to AKS or EKS, then torn down
- [ ] README: incident notes from the failure tests

**Stretch:** GitOps with Argo CD.

### 5. AI search app on the cloud: Feb 1 to 14

**MVP:** ask questions about a document set and get answers with citations. The app is deployed through the Project 2 pipeline and scored against an evaluation set.

**Tech:**
- LLM APIs: Claude, Azure OpenAI or Bedrock.
- Embeddings and chunking.
- Vector search: Chroma, LanceDB or Azure AI Search.
- RAG design and prompt design.
- Evals: a test set with scoring.
- Cost and latency tracking.

- [ ] Document set chosen and loaded
- [ ] Answers cite their sources
- [ ] 20-question eval set with a score tracked across changes
- [ ] Deployed using the existing pipeline
- [ ] README: before/after eval scores and what improved them

**Stretch:** agent tool-calling that queries the Project 1 API.

### 6. Security hardening: Feb 15 to 21

**MVP:** review Projects 2 to 5 and lock them down, with security checks running in the pipeline.

**Tech:**
- Least-privilege IAM and Azure RBAC.
- Secrets management: Key Vault and Secrets Manager.
- Image and dependency scanning: Trivy and Dependabot.
- IaC scanning: Checkov or tfsec.
- Container security basics.
- Threat modeling.

- [ ] No secrets in code or environment files
- [ ] Scans run in CI and fail on high-severity findings
- [ ] IAM roles reviewed and narrowed
- [ ] README: security findings and fixes

## Cost guardrails

- Set AWS and Azure budget alerts at $10 before creating any resource.
- Prefer free tiers, serverless and local clusters. Use managed Kubernetes (AKS or EKS) for 2 to 3 days at most.
- Tear everything down at the end of each working session (`terraform destroy` or a teardown script), unless something has to stay up.
- Target total cloud spend: under $50.
