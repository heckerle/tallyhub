# AWS infrastructure

Terraform for running TallyHub on AWS, in `us-east-2`.

```mermaid
flowchart LR
    client["Client"]
    actions["GitHub Actions<br/>test · build · deploy"]

    subgraph aws["AWS us-east-2"]
        subgraph vpc["VPC"]
            subgraph public["Public subnets"]
                alb["Load balancer<br/>HTTPS"]
                api["API container<br/>ECS Fargate"]
            end
            subgraph private["Private subnets"]
                db[("RDS Postgres 17")]
            end
        end
        ecr["ECR<br/>API images"]
        secrets["Secrets Manager<br/>database URL · JWT key"]
        budget["Budget<br/>$10/month alerts"]
    end

    client -- HTTPS --> alb
    alb -- "port 8000" --> api
    api -- "port 5432, TLS" --> db
    actions -- "push image" --> ecr
    actions -- "update service" --> api
    ecr -. "image at startup" .-> api
    secrets -. "injected at startup" .-> api
```

![GET /accounts answered by the API running on AWS](docs/live-api.png)

| Folder | What it manages | Lifetime |
|---|---|---|
| `bootstrap/` | Account-level resources: the monthly budget with its email alerts, the S3 bucket for Terraform state and the API image repository | Stays up |
| `app/` | Network, database, secrets and the API service ([ADR 0005](../../docs/decisions/0005-aws-hosting.md)) | Torn down when not in use |

## Apply the bootstrap configuration

You need Terraform 1.15+ and AWS CLI 2.32+.

```bash
aws login
cd infra/aws/bootstrap
cp terraform.tfvars.example terraform.tfvars   # then set your alert email
terraform init
terraform plan
terraform apply
```

AWS emails a verification link to a new alert address. Alerts are sent only after it is confirmed.

## Run the app stack

Costs roughly $0.07 an hour while it is up. Apply `bootstrap/` first, because it creates the image
repository.

```bash
# Build and push an image, tagged with the commit it was built from (from the repo root)
REPO=$(aws ecr describe-repositories --repository-names tallyhub-api \
  --query 'repositories[0].repositoryUri' --output text)
TAG=$(git rev-parse --short HEAD)
aws ecr get-login-password | docker login --username AWS --password-stdin ${REPO%/*}
docker build --platform linux/amd64 -t $REPO:$TAG services/api
docker push $REPO:$TAG

# Create the stack. The API's address is printed as api_url
cd infra/aws/app
terraform init
terraform apply -var image_tag=$TAG

# Remove everything that costs money by the hour. This deletes the database and its data
terraform destroy -var image_tag=$TAG
```

The container applies database migrations when it starts.

### Troubleshooting

- **`Unable to assume the service linked role`:** happens the first time an account uses ECS, while
  AWS is still creating the role. Run `terraform apply` again.
- **`The stub received bad data` from `docker login` on WSL:** the Windows credential store rejects
  the ECR password. Set `DOCKER_CONFIG` to a private directory for that shell, and delete the
  directory after pushing.

## Automatic deploys

Every push to `main` that touches the API or its workflow runs
[`api.yml`](../../.github/workflows/api.yml): lint, migrations and tests first, then a deploy job that
starts only if they pass. It builds the image, pushes it to ECR and runs [`deploy.sh`](deploy.sh),
which updates the running service and waits for the rollout. ECS shifts traffic gradually and rolls
back if health checks or error rates fail. If the app stack is torn down, the image is still pushed
and the rollout is skipped.

![Workflow run on main: the test job passes, then the deploy job](docs/pipeline.png)

GitHub signs in with OIDC, so no AWS keys are stored. The role in `bootstrap/github.tf` accepts only
this repository's `main` branch, and can only push API images and update this one service. Set its
ARN (`terraform output deploy_role_arn`) as the `AWS_DEPLOY_ROLE_ARN` repository variable.

Infrastructure changes are still applied by hand with Terraform. Pass the most recently deployed
image tag as `image_tag`, or the apply will put an older image back.

## Terraform state

State lives in the versioned S3 bucket `tallyhub-tfstate-heckerle`, one key per folder, with
S3 lockfiles preventing concurrent runs. The bucket has `prevent_destroy` set.

The bootstrap configuration creates the bucket that stores its own state. To set it up in a new
account, choose a new bucket name in `state.tf` and `backend.tf`, apply once with `backend.tf`
moved out of the folder, then restore it and run `terraform init -migrate-state`.
