# 0005: Host the API on ECS Express Mode with RDS

Date: 2026-12-29. Status: accepted.

## Context

The API needs a public HTTPS address, a Postgres database and a deploy that CI can run, at a cost
of a few dollars a week. The whole stack must be removable with `terraform destroy`.

## Decision

- **ECS Express Mode on Fargate** runs the container. It provides the load balancer, certificate
  and an AWS-owned HTTPS address, so no domain is needed.
- **RDS Postgres (`db.t4g.micro`)** stores the data in private subnets. Only the API's security
  group can reach it.
- **API tasks run in public subnets** and accept traffic only from inside the VPC. This avoids a
  NAT gateway, which costs more per hour than the load balancer.
- **Secrets Manager** holds the database URL and JWT key. ECS injects them when a task starts.
- **Two Terraform folders with separate state.** `bootstrap/` holds what must survive (budget,
  state bucket, image repository). `app/` holds everything billed by the hour.

## Alternatives

- **App Runner:** closed to new customers since April 30, 2026.
- **Standard ECS service with a hand-built load balancer:** more control, but needs a domain for
  HTTPS and many more resources.
- **Lambda:** cheapest when idle, but moves away from the container image that later projects reuse.

## Consequences

- Express Mode creates some resources outside Terraform's state. It must be destroyed before the
  IAM role it uses, which `depends_on` enforces.
- Generated passwords are stored in Terraform state, so access to the state bucket must stay
  restricted.
