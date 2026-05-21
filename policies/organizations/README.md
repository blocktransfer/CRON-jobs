# AWS Organizations policies

This directory is reserved for public-safe AWS Organizations policy source files.

Do not commit deployable production permissions here until the CloudFormation Git sync / deployment path has been reviewed.

Planned files:

- delegated-organizations-policy.json
- service-control-policies/*.json
- resource-control-policies/*.json
- tag-policies/*.json

Use placeholders in draft PRs until member account IDs, OU IDs, and deployment boundaries are intentionally reviewed.
