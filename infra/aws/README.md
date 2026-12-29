# AWS infrastructure

Terraform for running TallyHub on AWS, in `us-east-2`.

| Folder | What it manages | Lifetime |
|---|---|---|
| `bootstrap/` | Account-level resources: the monthly budget and its email alerts | Stays up |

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
