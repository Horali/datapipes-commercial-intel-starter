/**
 * Unified Node.js ESM starter covering all 5 commercial DataPipes Actors.
 */

const commercialSuite = [
    {
        key: 'b2b-domain',
        actor: 'datapipes/b2b-domain-dns-saas-intel',
        pricingUsdPer1k: 1.25,
        input: {
            domains: ['stripe.com', 'linear.app', 'apify.com'],
            checkHttpLiveness: true,
            includeSecurityTxt: true,
            includeHtmlTech: false,
            includeRdap: true,
            includeRawTxt: false,
            maxConcurrency: 5,
            maxDomains: 50,
        },
    },
    {
        key: 'ats-jobs',
        actor: 'datapipes/ats-company-jobs-scraper',
        pricingUsdPer1k: 2.0,
        input: {
            targets: ['ashby:linear', 'greenhouse:stripe', 'personio:personio', 'rippling:rippling'],
            keywords: ['engineer', 'sales', 'security'],
            requiredTechTags: [],
            outputMode: 'jobs',
            maxJobsPerCompany: 10,
            maxTotalJobs: 30,
        },
    },
    {
        key: 'prediction-markets',
        actor: 'datapipes/polymarket-kalshi-odds-scraper',
        pricingUsdPer1k: 1.5,
        input: {
            venues: ['polymarket', 'kalshi'],
            outputMode: 'unified_markets',
            query: 'fed',
            minVolumeUsd: 10000,
            excludeParlays: true,
            enableCrossVenueMatching: true,
            minMatchConfidence: 0.35,
            maxMarketsPerVenue: 15,
        },
    },
    {
        key: 'pdf-extractor',
        actor: 'datapipes/pdf-word-excel-text-extractor',
        pricingUsdPer1k: 1.5,
        input: {
            urls: [
                'https://pdfobject.com/pdf/sample.pdf',
                'https://arxiv.org/pdf/1706.03762.pdf',
            ],
            outputMode: 'document_summary',
            chunkSizeChars: 1200,
            minCharsPerPageForDigital: 40,
            maxPagesPerDocument: 100,
            maxFileSizeMb: 25,
        },
    },
    {
        key: 'eu-jobs',
        actor: 'datapipes/welcome-to-the-jungle-arbeitsagentur-jobs',
        pricingUsdPer1k: 1.5,
        input: {
            sources: ['wttj', 'arbeitsagentur'],
            query: 'software engineer',
            countries: ['DE', 'FR'],
            wttjIndex: 'wttj_jobs_production_en',
            remoteOnly: false,
            maxJobsPerSource: 15,
            maxTotalJobs: 30,
        },
    },
];

async function main() {
    if (process.argv.includes('--dry-run')) {
        console.log(JSON.stringify({ suite: 'datapipes-commercial-intel', actors: commercialSuite }, null, 2));
        return;
    }

    const token = process.env.APIFY_TOKEN;
    if (!token) {
        console.error('ERROR: Set APIFY_TOKEN in your environment first.');
        process.exitCode = 1;
        return;
    }

    const { ApifyClient } = await import('apify-client');
    const client = new ApifyClient({ token });
    const datasets = {};
    for (const step of commercialSuite) {
        const run = await client.actor(step.actor).call(step.input, {
            memory: 256,
            maxTotalChargeUsd: 0.25,
        });
        datasets[step.actor] = run.defaultDatasetId;
    }
    console.log(JSON.stringify({ datasets }, null, 2));
}

main().catch((err) => {
    console.error(err);
    process.exitCode = 1;
});
