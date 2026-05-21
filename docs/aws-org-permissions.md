# AWS Organizations permissions-as-code

This draft PR starts the repository shape for managing AWS Organizations permissions and policy intent from Git.

## Scope

This repository should contain only public-safe permission and policy infrastructure for the AWS organization, plus the scheduled jobs that use those controls.

Initial covered objects:

- AWS Organizations resource policy for delegated Organizations policy administration;
- AWS Organizations policies such as SCPs, RCPs, tag policies, backup policies, and AI services opt-out policies;
- CloudFormation templates and deployment metadata needed for Git sync;
- validation workflows that can run safely on public pull requests.

## Non-goals

This PR does not deploy anything to AWS yet.

It intentionally does not add:

- AWS access keys;
- private environment values;
- production account IDs beyond explicitly reviewed public identifiers;
- service credentials;
- automated deploy permissions from public pull requests.

## Deployment model

The intended production path is:

```text
public PR
  -> validation only
  -> reviewed merge to main
  -> CloudFormation Git sync or GitHub OIDC deploy role
  -> AWS Organizations policy update
```

Until CloudFormation Git sync is configured, the templates in this repository are documentation and review artifacts only.

## Review checklist

- [ ] Confirm which AWS account is the CloudFormation management account for these stacks.
- [ ] Confirm whether deployment will use CloudFormation Git sync or GitHub Actions OIDC.
- [ ] Replace placeholder account IDs and OU IDs only after review.
- [ ] Validate that root-level policies are not attached before test OU validation.
- [ ] Add CloudTrail review guidance for console-side drift.
