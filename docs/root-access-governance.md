# Centralized AWS root access: governance review

[Issue #7](https://github.com/blocktransfer/CRON-jobs/issues/7). This design does not enable a service, inspect the live organization, assume any AWS roles, remove credentials or change password recovery. Account identifiers, addresses and recovery material belong to a restricted inventory, not this branch.

[AWS IAM's centralized root access documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-enable-root-access.html) distinguishes disabling standing member credentials from permission to perform supported privileged actions. Some tasks can be handled centrally; others may require a tightly controlled root sign-in and recovery path. The management account's own recovery arrangement is a separate decision.

| Decision | Gate |
| --- | --- |
| Management account vs designated administrator | Security and account owners compare blast radius, operator separation, privileged task scope and continuity. Verify both positive and denied cases in an isolated test account before choosing. |
| Whether member root credentials can be removed | Confirm operational dependencies and custody/recovery responsibilities account by account. Record review and test results privately; no blanket deletion while any dependency is unresolved. |
| Recovery controls | Approve distinct incident/recovery operators, independent evidence and tested break-glass access before blocking recovery. Document how necessary root-only tasks get approved and how temporary privileges terminate. |
| Audit evidence | Privately capture scope, credential status, timestamp and verifier; minimize fields and account identifiers in any public process description. Periodic re-verification does not grant credentials or change configuration. |
| Where policy lives | Publish high-level governance only after approval by the organization owner. Keep account inventory, recovery controls, evidence and procedures in the restricted operations system. Treat configuration automation as a later separately approved change. |

Use synthetic or disposable accounts to rehearse disabled ordinary access, permitted privileged actions, denied unauthorized recovery, and verified return to the baseline. Do not use accounts holding regulated records, issuer credentials or tax material as test subjects.
