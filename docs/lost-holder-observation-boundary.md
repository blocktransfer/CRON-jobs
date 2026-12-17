# Lost-holder job: read-only review candidates

[Issue #3](https://github.com/blocktransfer/CRON-jobs/issues/3). Design boundary only. It does not classify a person as lost, search private databases, fetch ledger activity, schedule notifications or expose claim codes.

Review the authoritative [lost-securityholder rule](https://www.ecfr.gov/current/title-17/chapter-II/part-240/section-240.17Ad-17) with the policy owner. Require an approved mapping of source events and timing to policy before matching anything. A transaction on a ledger, a reused address, missing activity or a claim code is not by itself proof of identity, contactability, or a change in regulatory status. Do not join public ledger records to investor identities without separate authorization and reviewed safeguards.

Proposed boundary: designated private system emits a normalized observation with opaque internal record/event IDs, approved observation type, original occurrence time, observation time and policy version. Scheduled intake validates the shape and gives the policy owner a review candidate; it never calculates legal deadlines from guessed timestamps or changes an investor state. Deduplicate by a private event key, deny malformed or unknown sources, and keep reconciliation, errors, PII and underlying evidence in authorized custody. Do not use a raw claim code as a lookup or log key.

Before implementation, decide the authoritative source, permitted queue coverage, approval role, treatment of contradictory or absent events, and privacy controls. Test repeated delivery, stale events, a source claiming the wrong holder, no investor association, and handoff failure using only fabricated records. No real schedule or account-linking was implemented.
