# DataPipes Commercial Intelligence Suite Starter Kit (5 Apify Actors)

[![Run on Apify](https://apify.com/button/button.svg)](https://apify.com/datapipes)
[![Domain Tech Stack & DMARC Checker](https://apify.com/actor-badge?actor=datapipes/b2b-domain-dns-saas-intel)](https://apify.com/datapipes/b2b-domain-dns-saas-intel)
[![ATS Jobs Scraper](https://apify.com/actor-badge?actor=datapipes/ats-company-jobs-scraper)](https://apify.com/datapipes/ats-company-jobs-scraper)
[![Polymarket & Kalshi Scraper](https://apify.com/actor-badge?actor=datapipes/polymarket-kalshi-odds-scraper)](https://apify.com/datapipes/polymarket-kalshi-odds-scraper)
[![PDF Text Extractor](https://apify.com/actor-badge?actor=datapipes/pdf-word-excel-text-extractor)](https://apify.com/datapipes/pdf-word-excel-text-extractor)
[![Welcome to the Jungle & Arbeitsagentur Jobs](https://apify.com/actor-badge?actor=datapipes/welcome-to-the-jungle-arbeitsagentur-jobs)](https://apify.com/datapipes/welcome-to-the-jungle-arbeitsagentur-jobs)

Unified **Python**, **Node.js**, **Apify CLI**, **GitHub Actions**, and **MCP** starter kit for all 5 commercial, proxy-free, `LIMITED_PERMISSIONS` **[DataPipes Actors](https://apify.com/datapipes)** engineered for Clay, n8n, Windmill, Activepieces, Make, and AI agents:

1. **[`datapipes/b2b-domain-dns-saas-intel`](https://apify.com/datapipes/b2b-domain-dns-saas-intel)** (`$0.00125/domain`, `$1.25/1k`) — **Domain Tech Stack, DNS & DMARC Checker (B2B Email)** (`domainStatus` live/parked/redirect/dead, DNS/MX, recursive SPF 10-lookup PermError, DMARC/BIMI/MTA-STS/DKIM, Trust Center & Statuspage CNAMEs, `security.txt`, 50+ SaaS + 31 HTML tech).
2. **[`datapipes/ats-company-jobs-scraper`](https://apify.com/datapipes/ats-company-jobs-scraper)** (`$0.002/job`, `$2.00/1k`) — **ATS Jobs Scraper: Greenhouse, Lever, Ashby & Personio** (9 ATS boards including Lever US/EU, BreezyHR, Rippling, Workable, and SmartRecruiters + Clay 1-row-per-company velocity mode).
3. **[`datapipes/polymarket-kalshi-odds-scraper`](https://apify.com/datapipes/polymarket-kalshi-odds-scraper)** (`$0.0015/market`, `$1.50/1k`) — **Polymarket & Kalshi Scraper — Live Odds & Markets API** (`schemaVersion: "1.0.0"`, de-vigged probabilities, liquidity velocity, and cross-venue resolution-rule diffs).
4. **[`datapipes/pdf-word-excel-text-extractor`](https://apify.com/datapipes/pdf-word-excel-text-extractor)** (`$0.0015/doc`, `$1.50/1k`) — **PDF Text Extractor (PDF, Word & Excel to Markdown)** (6-input batch PDF, DOCX, XLSX, PPTX, and ZIP extractor outputting deduplicated Markdown tables, RAG chunks, and explicit 1-based `ocrPageIndices`).
5. **[`datapipes/welcome-to-the-jungle-arbeitsagentur-jobs`](https://apify.com/datapipes/welcome-to-the-jungle-arbeitsagentur-jobs)** (`$0.0015/job`, `$1.50/1k`) — **Welcome to the Jungle & Arbeitsagentur Jobs Scraper** (GDPR-safe European tech & startup jobs combining WTTJ and Germany Arbeitsagentur REST v6 into one flat schema).

## 1-Line Apify CLI Smoke Runs

```bash
# 1. Domain Tech Stack, DNS & DMARC Checker (B2B Email) ($1.25 / 1k domains)
apify call datapipes/b2b-domain-dns-saas-intel --memory=256 --max-total-charge-usd=0.25 --input '{"domains":["stripe.com","linear.app","apify.com"],"checkHttpLiveness":true,"includeSecurityTxt":true,"includeRdap":true,"includeHtmlTech":false}'

# 2. ATS Jobs Scraper: Greenhouse, Lever, Ashby & Personio ($2.00 / 1k jobs)
apify call datapipes/ats-company-jobs-scraper --memory=256 --max-total-charge-usd=0.25 --input '{"targets":["ashby:linear","greenhouse:stripe","personio:personio"],"outputMode":"jobs","maxJobsPerCompany":10,"maxTotalJobs":30}'

# 3. Polymarket & Kalshi Scraper — Live Odds & Markets API ($1.50 / 1k markets)
apify call datapipes/polymarket-kalshi-odds-scraper --memory=256 --max-total-charge-usd=0.25 --input '{"venues":["polymarket","kalshi"],"outputMode":"unified_markets","query":"fed","excludeParlays":true,"enableCrossVenueMatching":true,"maxMarketsPerVenue":15}'

# 4. PDF Text Extractor (PDF, Word & Excel to Markdown) ($1.50 / 1k docs — exact 6 inputs)
apify call datapipes/pdf-word-excel-text-extractor --memory=256 --max-total-charge-usd=0.25 --input '{"urls":["https://pdfobject.com/pdf/sample.pdf","https://arxiv.org/pdf/1706.03762.pdf"],"outputMode":"document_summary","chunkSizeChars":1200,"minCharsPerPageForDigital":40,"maxPagesPerDocument":100,"maxFileSizeMb":25}'

# 5. Welcome to the Jungle & Arbeitsagentur Jobs Scraper ($1.50 / 1k jobs)
apify call datapipes/welcome-to-the-jungle-arbeitsagentur-jobs --memory=256 --max-total-charge-usd=0.25 --input '{"sources":["wttj","arbeitsagentur"],"query":"software engineer","countries":["DE","FR"],"maxJobsPerSource":15,"maxTotalJobs":30}'
```

## Quickstart: Python (`apify-client`)

```bash
pip install -r python/requirements.txt
export APIFY_TOKEN="your_apify_token"
python python/run_suite.py --dry-run                 # Print all 5 commercial Actor payloads
python python/run_suite.py --actor b2b-domain        # Run one Actor with $0.25 hard cap
python python/run_suite.py --actor all --max-usd 0.25
```

## Quickstart: Node.js (`apify-client`)

```bash
cd node && npm install
export APIFY_TOKEN="your_apify_token"
node index.mjs --dry-run                             # Print all 5 commercial Actor payloads
node index.mjs                                       # Run selected suite step on Apify Cloud
```

## Scheduled GitHub Actions Workflow

See [`.github/workflows/run-datapipes.yml`](.github/workflows/run-datapipes.yml) using `apify/setup-apify-cli-action`. Store `APIFY_TOKEN` in **Settings -> Secrets and variables -> Actions**.

## Honest Cost & Benchmark Table

All 5 commercial Actors run at `128–256 MB` RAM with **zero proxies**, **zero personal PII**, and **all-inclusive Pay-Per-Event (PPE)** billing (platform compute included).

| Actor Slug | Event Price | Cost per 1,000 | Apify Cloud AWS Verification | Honest Scope & Limits |
|---|---:|---:|---|---|
| `datapipes/b2b-domain-dns-saas-intel` | `$0.00125 / domain` | **`$1.25`** | Dual-DoH + liveness, `256 MB` | Pure DNS always proxy-free; optional HTML tech skips WAF blocks cleanly |
| `datapipes/ats-company-jobs-scraper` | `$0.002 / job` | **`$2.00`** | `100%` HTTP 200 (`11–597 ms` median) | Public ATS boards only (8 platforms); comp present when employer publishes |
| `datapipes/polymarket-kalshi-odds-scraper` | `$0.0015 / market` | **`$1.50`** | `100%` HTTP 200 (`11.9–43.2 ms` median) | Read-only live metadata & rule diffs; no order execution |
| `datapipes/pdf-word-excel-text-extractor` | `$0.0015 / doc` | **`$1.50`** | 6 inputs, PDF/DOCX/XLSX/PPTX/ZIP | Digital extraction + `ocrPageIndices` router; does not run Vision OCR itself |
| `datapipes/welcome-to-the-jungle-arbeitsagentur-jobs` | `$0.0015 / job` | **`$1.50`** | WTTJ `272 ms`, Arbeitsagentur `1,304 ms` | Official public EU startup & German BA REST v6 listings; zero candidate PII |

## Sample Output

See [`sample-output/sample.json`](sample-output/sample.json) and [`sample-output/sample.csv`](sample-output/sample.csv).

## Pinned Apify MCP Config (All 5 Commercial Tools)

```json
{
  "mcpServers": {
    "apify-datapipes-commercial-suite": {
      "url": "https://mcp.apify.com?tools=datapipes/b2b-domain-dns-saas-intel,datapipes/ats-company-jobs-scraper,datapipes/polymarket-kalshi-odds-scraper,datapipes/pdf-word-excel-text-extractor,datapipes/welcome-to-the-jungle-arbeitsagentur-jobs"
    }
  }
}
```
