"""Unified Python runner for all 5 commercial DataPipes Actors."""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Any


def build_suite_plan(*, max_usd_per_actor: float = 0.25) -> list[dict[str, Any]]:
    """Build deterministic run plan matching exact Pydantic schemas for all 5 commercial Actors."""
    return [
        {
            "key": "b2b-domain",
            "actor": "datapipes/b2b-domain-dns-saas-intel",
            "pricingUsdPer1k": 1.25,
            "memoryMbytes": 256,
            "maxTotalChargeUsd": max_usd_per_actor,
            "input": {
                "domains": ["stripe.com", "linear.app", "apify.com"],
                "checkHttpLiveness": True,
                "includeSecurityTxt": True,
                "includeHtmlTech": False,
                "includeRdap": True,
                "includeRawTxt": False,
                "maxConcurrency": 5,
                "maxDomains": 50,
            },
        },
        {
            "key": "ats-jobs",
            "actor": "datapipes/ats-company-jobs-scraper",
            "pricingUsdPer1k": 2.00,
            "memoryMbytes": 256,
            "maxTotalChargeUsd": max_usd_per_actor,
            "input": {
                "targets": ["ashby:linear", "greenhouse:stripe", "personio:personio", "rippling:rippling"],
                "keywords": ["engineer", "sales", "security"],
                "requiredTechTags": [],
                "outputMode": "jobs",
                "maxJobsPerCompany": 10,
                "maxTotalJobs": 30,
            },
        },
        {
            "key": "prediction-markets",
            "actor": "datapipes/polymarket-kalshi-odds-scraper",
            "pricingUsdPer1k": 1.50,
            "memoryMbytes": 256,
            "maxTotalChargeUsd": max_usd_per_actor,
            "input": {
                "venues": ["polymarket", "kalshi"],
                "outputMode": "unified_markets",
                "query": "fed",
                "minVolumeUsd": 10000,
                "excludeParlays": True,
                "enableCrossVenueMatching": True,
                "minMatchConfidence": 0.35,
                "maxMarketsPerVenue": 15,
            },
        },
        {
            "key": "pdf-extractor",
            "actor": "datapipes/pdf-word-excel-text-extractor",
            "pricingUsdPer1k": 1.50,
            "memoryMbytes": 256,
            "maxTotalChargeUsd": max_usd_per_actor,
            "input": {
                "urls": [
                    "https://pdfobject.com/pdf/sample.pdf",
                    "https://arxiv.org/pdf/1706.03762.pdf",
                ],
                "outputMode": "document_summary",
                "chunkSizeChars": 1200,
                "minCharsPerPageForDigital": 40,
                "maxPagesPerDocument": 100,
                "maxFileSizeMb": 25,
            },
        },
        {
            "key": "eu-jobs",
            "actor": "datapipes/welcome-to-the-jungle-arbeitsagentur-jobs",
            "pricingUsdPer1k": 1.50,
            "memoryMbytes": 256,
            "maxTotalChargeUsd": max_usd_per_actor,
            "input": {
                "sources": ["wttj", "arbeitsagentur"],
                "query": "software engineer",
                "countries": ["DE", "FR"],
                "wttjIndex": "wttj_jobs_production_en",
                "remoteOnly": False,
                "maxJobsPerSource": 15,
                "maxTotalJobs": 30,
            },
        },
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description="Run all 5 commercial DataPipes Actors.")
    parser.add_argument("--dry-run", action="store_true", help="Print 5-Actor suite plan without calling Apify.")
    parser.add_argument(
        "--actor",
        choices=("all", "b2b-domain", "ats-jobs", "prediction-markets", "pdf-extractor", "eu-jobs"),
        default="all",
        help="Select one commercial Actor or run all 5.",
    )
    parser.add_argument("--max-usd", type=float, default=0.25, help="Hard maxTotalChargeUsd cap per Actor.")
    args = parser.parse_args()

    plan = build_suite_plan(max_usd_per_actor=args.max_usd)
    selected = plan if args.actor == "all" else [step for step in plan if step["key"] == args.actor]

    if args.dry_run:
        print(json.dumps({"suite": "datapipes-commercial-intel", "actors": selected}, indent=2))
        return 0

    token = os.getenv("APIFY_TOKEN")
    if not token:
        print("ERROR: Set APIFY_TOKEN in your environment first.", file=sys.stderr)
        return 1

    from apify_client import ApifyClient  # noqa: PLC0415

    client = ApifyClient(token)
    results: dict[str, str] = {}
    for step in selected:
        run = client.actor(step["actor"]).call(
            run_input=step["input"],
            memory_mbytes=step["memoryMbytes"],
            max_total_charge_usd=step["maxTotalChargeUsd"],
        )
        results[step["actor"]] = run["defaultDatasetId"]
    print(json.dumps({"datasets": results}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
