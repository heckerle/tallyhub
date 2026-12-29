# AWS infrastructure

Terraform for running TallyHub on AWS, in `us-east-2`.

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

## Terraform state

State lives in the versioned S3 bucket `tallyhub-tfstate-heckerle`, one key per folder, with
S3 lockfiles preventing concurrent runs. The bucket has `prevent_destroy` set.

The bootstrap configuration creates the bucket that stores its own state. To set it up in a new
account, choose a new bucket name in `state.tf` and `backend.tf`, apply once with `backend.tf`
moved out of the folder, then restore it and run `terraform init -migrate-state`.
