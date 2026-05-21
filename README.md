# CRON jobs

This repository keeps scheduled BlockTransfer operational jobs and related public infrastructure automation separate from application repositories.

## AWS Organizations permissions-as-code

This repository will also hold the public source of truth for AWS Organizations permission and policy configuration that can be deployed after CloudFormation Git sync or an equivalent GitHub OIDC deployment path is configured.

The immediate goal is intentionally narrow:

- keep organization-wide AWS permission intent visible in Git;
- validate policy and CloudFormation syntax before changes are merged;
- avoid storing secrets, access keys, private ARNs, or account-specific sensitive details in the repository;
- leave actual deployment disabled until the AWS-side Git sync / deployment role is created and reviewed.

See [`docs/aws-org-permissions.md`](docs/aws-org-permissions.md) for the rollout plan.
