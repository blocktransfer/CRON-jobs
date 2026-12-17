# Odyssey record retention migration: preflight

[Issue #9](https://github.com/blocktransfer/CRON-jobs/issues/9), scoped to job and handoff design. This repository does not contain the previous job, approved record inventory, signed undertaking, production endpoints, or deployment configuration.

Start from [17 CFR 240.17Ad-7](https://www.ecfr.gov/current/title-17/chapter-II/part-240/section-240.17Ad-7). Paragraph (f)(6) addresses a written undertaking when a third party maintains or preserves covered electronic/micrographic records and does not shift away the transfer agent's responsibility. Paragraph (g) describes a separate written-agreement issue for certain outside-maintained records. Have counsel and the records owner determine applicability, the relevant agency, the required records and media, and the exact approved undertakings before enabling scheduled custody duties. A job, verified checksum or AWS service feature is not evidence that an undertaking was filed or that the retention arrangement complies.

1. Freeze the existing approved source and retention/disposition policy. Define the successor's authorized custody and access, metadata/index version, readability and promptly exportable record format with the records owner. Keep legal holds independent of lifecycle rules.
2. Use dry runs with fabricated records: produce a bounded manifest of count, format version, digest algorithm/hash, previous checkpoint, duplicate and omission counts, and verification state. Put production evidence in the authorized private records system, never GitHub. Do not export real records or object paths as test fixtures.
3. Exercise integrity checks, export/review access, lost credentials/KMS recovery, restore into a separate target, interrupted copy and resumption. Verify the old store remains intact and retry does not replace newer writes. Do not delete originals after a copy.
4. Before any cutover, obtain documented owner/compliance authorization, any required third-party documentation, a private reconciliation report, a tested rollback, and confirmation the old custody path can remain available. Rotate/retire jobs only as expressly approved.

No record transfer, policy determination, undertaking, retention clock, issuer record or live resource was accessed or changed.
