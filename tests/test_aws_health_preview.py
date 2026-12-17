import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch

from aws_health.preview import lambda_handler, preview

A = "000000000011"
R = "000000000022"
LABELS = {A: "account-a", R: "account-b"}
EVENT = {
    "account": R,
    "source": "aws.health",
    "detail-type": "AWS Health Event",
    "region": "eu-west-1",
    "time": "2026-12-17T09:45:00Z",
    "resources": ["arn:aws:lambda:us-east-2:000000000011:function:example-issuer"],
    "detail": {"affectedAccount": A, "service": "LAMBDA", "eventRegion": "us-east-2",
               "eventTypeCategory": "scheduledChange", "eventArn": "arn:aws:health:example",
               "eventDescription": [{"latestDescription": "support case and person@example.invalid"}],
               "affectedEntities": [{"entityValue": "CERT-EXAMPLE"}], "tags": {"team": "Example Issuer"}},
}


class HealthPreviewTests(unittest.TestCase):
    def test_only_known_values_and_static_phrase_are_returned(self):
        result = preview(EVENT, LABELS)
        self.assertEqual(result["status"], "preview")
        self.assertFalse(result["posted"])
        self.assertEqual(result["notice"]["region"], "us-east-2")
        self.assertEqual(result["notice"]["account"], "account-a")
        self.assertEqual(set(result["notice"]), {"service", "region", "account", "category", "timestamp", "summary"})
        for forbidden in (A, R, "arn:", "support case", "person@", "CERT-", "Example Issuer", "eu-west-1"):
            self.assertNotIn(forbidden, json.dumps(result))

    def test_rejects_unrecognized_or_malformed_fields(self):
        for change in ({"service": ["LAMBDA"]}, {"eventRegion": "company@example.invalid"},
                       {"eventTypeCategory": "weird"}, {"affectedAccount": "customer-id"}):
            self.assertEqual(preview({**EVENT, "detail": {**EVENT["detail"], **change}}, LABELS),
                             {"status": "suppressed", "posted": False})
        for change in ({"time": "2026-02-30T09:45:00Z"}, {"source": "aws.notifications"},
                       {"detail-type": "AWS Health Abuse Event"}, {"detail": []}):
            self.assertEqual(preview({**EVENT, **change}, LABELS)["status"], "suppressed")
        self.assertEqual(preview(EVENT, {A: "client-name"})["status"], "suppressed")
        self.assertEqual(preview(EVENT, {R: "account-b"})["status"], "suppressed")

    def test_handler_suppresses_bad_environment_and_returns_preview_only(self):
        with patch.dict(os.environ, {"AWS_HEALTH_PUBLIC_ALIASES": "not json"}):
            self.assertEqual(lambda_handler(EVENT, None)["status"], "suppressed")
        with patch.dict(os.environ, {"AWS_HEALTH_PUBLIC_ALIASES": json.dumps(LABELS)}):
            self.assertFalse(lambda_handler(EVENT, None)["posted"])

    def test_cli_reads_local_fixtures_and_never_emits_raw_event(self):
        with tempfile.TemporaryDirectory() as tmp:
            files = [Path(tmp, name) for name in ("event.json", "aliases.json")]
            files[0].write_text(json.dumps(EVENT))
            files[1].write_text(json.dumps(LABELS))
            p = subprocess.run([sys.executable, "aws_health/preview.py", *map(str, files)],
                               capture_output=True, text=True, check=True)
            self.assertEqual(json.loads(p.stdout)["status"], "preview")
            self.assertNotIn("example-issuer", p.stdout + p.stderr)


if __name__ == "__main__":
    unittest.main()
