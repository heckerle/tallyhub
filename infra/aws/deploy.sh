#!/usr/bin/env bash
# Point the running API at a new image and wait for the rollout to finish.
# Usage: deploy.sh <image-uri>
set -euo pipefail

image=${1:?usage: deploy.sh <image-uri>}
region=${AWS_REGION:-us-east-2}
poll_seconds=${POLL_SECONDS:-15}
max_polls=${MAX_POLLS:-100}
account=$(aws sts get-caller-identity --query Account --output text)
service="arn:aws:ecs:$region:$account:service/default/tallyhub-api"

# The app stack is torn down when it isn't in use. That is not a failed deploy: the image is
# already pushed, and the next `terraform apply` can use it.
if ! current=$(aws ecs describe-express-gateway-service --service-arn "$service" 2>&1); then
  if grep -qE "ServiceNotFoundException|ClusterNotFoundException|ResourceNotFoundException" <<<"$current"; then
    echo "::notice::The app stack is not running, so nothing was deployed. Image: $image"
    exit 0
  fi
  echo "$current" >&2
  exit 1
fi

status=$(jq -r '.service.status.statusCode' <<<"$current")
if [[ $status != ACTIVE ]]; then
  echo "::notice::The app stack is $status, so nothing was deployed. Image: $image"
  exit 0
fi

# Resend the whole container definition so the port, variables and secrets are kept.
container=$(jq -c --arg image "$image" \
  '.service.activeConfigurations[0].primaryContainer | .image = $image' <<<"$current")

previous=$(aws ecs list-service-deployments --cluster default --service "$service" \
  --query 'serviceDeployments[0].serviceDeploymentArn' --output text)
aws ecs update-express-gateway-service --service-arn "$service" \
  --primary-container "$container" --query 'service.status' --output json
echo "Deploying $image"

for ((i = 0; i < max_polls; i++)); do
  sleep "$poll_seconds"
  read -r deployment state < <(aws ecs list-service-deployments --cluster default \
    --service "$service" \
    --query 'serviceDeployments[0].[serviceDeploymentArn,status]' --output text)

  if [[ $deployment == "$previous" ]]; then
    echo "Waiting for the rollout to start"
    continue
  fi

  echo "Rollout: $state"
  case $state in
    SUCCESSFUL) exit 0 ;;
    STOPPED | ROLLBACK_SUCCESSFUL | ROLLBACK_FAILED)
      echo "::error::Rollout ended as $state. ECS keeps or restores the previous version."
      exit 1
      ;;
  esac
done

echo "::error::Timed out waiting for the rollout."
exit 1
