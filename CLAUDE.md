# TallyHub: Side Project Sprint (Dec 14, 2026 to Feb 28, 2027)

One system built in six layers, one per project, to earn hands-on experience in APIs, AWS, Azure,
ERP integration, Kubernetes, observability, AI, and DevSecOps. Full plan: `docs/plan.md`.

## Current project
<!-- Update this block when a project ships. -->
- **Project 1: REST API** (`services/api/`), ship by **Dec 20, 2026**
- MVP: a personal finance API (accounts, transactions, net-worth snapshots) with JWT login,
  OpenAPI docs, migrations, and 10+ passing tests.

## Roadmap
| # | Project | Folder(s) | Ship by |
|---|---|---|---|
| 1 | REST API (FastAPI + Postgres) | `services/api/` | Dec 20 |
| 2 | Ship it on AWS (Docker, Terraform, CI/CD) | `infra/aws/`, `.github/workflows/` | Jan 3 |
| 3 | ERP integration on Azure (Odoo/ERPNext, Functions, Service Bus) | `services/erp-sync/`, `infra/azure/` | Jan 17 |
| 4 | Kubernetes + observability (Helm, Prometheus, Grafana) | `deploy/` | Jan 31 |
| 5 | AI search app (RAG + evals) | `services/ai-search/` | Feb 14 |
| 6 | Security hardening (IAM, secrets, scanning) | across repo | Feb 21 |

## Repo layout
```
services/      one folder per deployable service
infra/         Terraform/Bicep, one folder per cloud
deploy/        Kubernetes manifests and Helm charts
docs/          plan.md, architecture diagrams, decisions/ (short ADRs)
.github/       CI/CD and security workflows
```

## How to work with me (Luke)
- I'm learning. Plan before writing code, and explain each new concept when we first hit it.
- The first time we use a new tool (first Terraform module, first Helm chart), guide me while
  I write it instead of writing it all for me.
- Keep changes small: one branch and one PR per feature, with Conventional Commit messages
  (`feat:`, `fix:`, `docs:`, `chore:`, `infra:`).
- Hold me to the ship date. If we're behind, suggest what to cut and move it to the v2 list in
  the project's README.

## Conventions
- Python 3.12, FastAPI, SQLAlchemy + Alembic, pytest. Format with ruff.
- Every service has its own README: what it does, how to run it, how to test it.
- Config through environment variables; `.env.example` is committed, `.env` never is.
- Record any significant design choice as a short ADR in `docs/decisions/`.

## Safety rules
- Never commit secrets, keys, or `.env` files.
- Never run `terraform apply`, `terraform destroy`, `kubectl` against a cloud cluster, or any
  command that creates or deletes cloud resources without asking me first.
- Budget alerts ($10) must exist before any cloud resources are created. Remind me to tear down
  anything that costs money at the end of a session.

## Definition of done (every project)
1. Works end to end (deployed or runnable with one command).
2. README with an architecture diagram and screenshots.
3. Tests pass in CI.
4. Build-in-public post drafted.
