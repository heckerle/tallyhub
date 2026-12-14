# 0001: One repo for all six projects

- **Status:** Accepted
- **Date:** 2026-12-13

## Context

The roadmap builds one system, TallyHub, in six layers: an API, AWS deployment,
ERP integration on Azure, Kubernetes and observability, AI search, and security
hardening. Each layer builds on the ones before it. For example, the AWS pipeline
deploys the API, and the Helm charts run it.

## Decision

Keep everything in one Git repository (a "monorepo"), using the layout in CLAUDE.md:

- `services/`: one folder per deployable service (`api/`, `erp-sync/`, `ai-search/`)
- `infra/`: Terraform or Bicep, one folder per cloud
- `deploy/`: Kubernetes manifests and Helm charts
- `docs/`: the plan, diagrams, and these decision records
- `.github/`: CI/CD and security workflows

## Consequences

- One place to clone, one README to tell the whole story, and changes that span
  layers (an API change plus its Terraform) fit in a single PR.
- CI has to know which folder changed, so later workflows will use path filters
  so that an `infra/` change doesn't rerun the API tests.
- Each service still has its own README, dependencies, and tests, so it could be
  split into its own repo later if needed.
