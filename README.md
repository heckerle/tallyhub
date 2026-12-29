# TallyHub

A personal finance platform built in layers, from a REST API up through cloud infrastructure, ERP
integration, Kubernetes, AI search and security hardening. Each layer ships on its own and builds on
the ones below it.

## Layers

| # | Layer | Folder | Status |
|---|---|---|---|
| 1 | REST API: FastAPI, Postgres, JWT login | [`services/api`](services/api/README.md) | Shipped |
| 2 | AWS: Docker, Terraform, CI/CD to ECS Fargate | [`infra/aws`](infra/aws/README.md) | In progress |
| 3 | ERP integration on Azure | | Planned |
| 4 | Kubernetes and observability | | Planned |
| 5 | AI search with retrieval and evals | | Planned |
| 6 | Security hardening | | Planned |

Each layer's README covers its architecture, how to run it and how to test it. The full roadmap is in
[`docs/plan.md`](docs/plan.md), and design decisions are recorded in [`docs/decisions`](docs/decisions).

## Quick start

With Docker installed:

```bash
cp .env.example .env            # then change the password and JWT key
docker compose up --build
```

The API's interactive docs are then at <http://localhost:8000/docs>.

## Deployment

A push to `main` that changes the API runs the tests, builds a container image and rolls it out to AWS.
GitHub signs in with short-lived credentials, and all infrastructure is defined in Terraform.
The AWS environment is torn down when not in use to keep costs near zero.

![Workflow run on main: the test job passes, then the deploy job](infra/aws/docs/pipeline.png)

## License

[MIT](LICENSE)
