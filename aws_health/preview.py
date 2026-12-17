#!/usr/bin/env python3
"""Render an AWS Health event into a minimal local issue-comment preview."""
import argparse
from collections.abc import Mapping
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import stat

MAX_INPUT = 128 * 1024
CATEGORIES = {
    "issue": "AWS Health reported a service issue. Authorized operators can review the event in AWS.",
    "scheduledChange": "AWS Health reported a scheduled change. Authorized operators can review timing in AWS.",
    "accountNotification": "AWS Health issued an account notice. Authorized operators can review it in AWS.",
}
# Deliberately finite. Extend using reviewed AWS service and region codes,
# never copy a string that merely looks like an allowed provider identifier.
SERVICES = frozenset({"EC2", "ELASTICLOADBALANCING", "LAMBDA", "RDS", "ROUTE53", "S3", "DYNAMODB", "IAM", "CLOUDFRONT"})
REGIONS = frozenset({"global", "us-east-1", "us-east-2", "us-west-1", "us-west-2", "eu-west-1", "eu-west-2",
                     "eu-central-1", "ap-southeast-1", "ap-southeast-2", "ap-northeast-1", "ca-central-1"})
ACCOUNT = re.compile(r"[0-9]{12}")
ALIAS = re.compile(r"account-[a-z0-9]{1,8}")
TIME = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")


def clean_event(event, aliases):
    if not isinstance(event, Mapping) or not isinstance(aliases, Mapping):
        return None
    if event.get("source") != "aws.health" or event.get("detail-type") != "AWS Health Event":
        return None
    detail = event.get("detail")
    if not isinstance(detail, Mapping):
        return None
    service = detail.get("service")
    region = detail.get("eventRegion")
    category = detail.get("eventTypeCategory")
    stamp = event.get("time")
    # For organization notifications the recipient may be the management or
    # delegated administrator account, not the affected member account.
    account = detail.get("affectedAccount", event.get("account"))
    if not all(isinstance(raw, str) for raw in (service, region, category, stamp, account)):
        return None
    if service not in SERVICES or region not in REGIONS or category not in CATEGORIES:
        return None
    if not ACCOUNT.fullmatch(account) or not TIME.fullmatch(stamp):
        return None
    try:
        observed = datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        return None
    alias = aliases.get(account)
    if not isinstance(alias, str) or not ALIAS.fullmatch(alias):
        return None
    return {
        "service": service,
        "region": region,
        "account": alias,
        "category": category,
        "timestamp": observed.isoformat().replace("+00:00", "Z"),
        "summary": CATEGORIES[category],
    }


def preview(event, aliases):
    safe = clean_event(event, aliases)
    if safe is None:
        return {"status": "suppressed", "posted": False}
    return {"status": "preview", "posted": False, "notice": safe, "body": "\n".join([
        "### AWS Health notice",
        "",
        f"- Service: {safe['service']}",
        f"- Region: {safe['region']}",
        f"- Account: {safe['account']}",
        f"- Category: {safe['category']}",
        f"- Time (UTC): {safe['timestamp']}",
        "",
        safe["summary"],
    ])}


def lambda_handler(event, _context):
    """Dry-run Lambda entry point. No outbound connection or raw logging."""
    try:
        aliases = json.loads(os.getenv("AWS_HEALTH_PUBLIC_ALIASES", "{}"))
    except (TypeError, ValueError):
        return {"status": "suppressed", "posted": False}
    return preview(event, aliases)


def read_fixture(path):
    with path.open("rb") as handle:
        if not stat.S_ISREG(os.fstat(handle.fileno()).st_mode):
            raise ValueError("fixtures must be local regular files")
        data = handle.read(MAX_INPUT + 1)
        if len(data) > MAX_INPUT:
            raise ValueError("fixture too large")
        return json.loads(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("event", type=Path)
    parser.add_argument("aliases", type=Path)
    args = parser.parse_args()
    try:
        result = preview(read_fixture(args.event), read_fixture(args.aliases))
    except (OSError, UnicodeError, ValueError):
        parser.exit(2, "Invalid local fixture. No notice posted.\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
