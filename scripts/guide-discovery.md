# Guide discovery automation

Jekyll already generates `/sitemap.xml` using `jekyll-sitemap`. `robots.txt`
already advertises it. New published guides do not need individual sitemap
edits. Register this sitemap once in the correct Search Console property;
Google can discover later additions through that same URL.

`.github/workflows/guide-discovery.yml` adds a verification step without replacing
the existing GitHub Pages publishing process:

- On a Pages build event, audit the live site, allowing time for deployment and
  CDN propagation. The workflow must be on the default branch.
- Also audit daily at 10:17 Asia/Taipei and allow a manual run from Actions.
- Derive expected URLs from `axyra/sheets/*/guides/*.md` front matter. This covers
  Java and .NET guides, including the overview pages. Skip only explicit
  `published: false` or `sitemap: false` pages.
- Require sitemap membership, a robots.txt sitemap declaration, Googlebot crawl
  access, a direct HTTP 200 HTML response, the expected canonical URL, and no
  `noindex` directives. A source `noindex: true` is still checked, so an accidental
  exclusion is visible.
- Save a JSON report and Actions summary. Fail the workflow when a discovery
  check fails; use the normal GitHub Actions failure notifications.

A successful audit means the pages are discoverable through the sitemap and
passed these live checks. It does **not** mean Google has crawled or indexed them.
It also does not compare the deployed article body with its latest source commit.

## Optional Search Console integration (one-time setup)

The live audit works without Google credentials. To enable sitemap submission
and actual Google index-status reports:

1. Enable the Search Console API in your Google Cloud project.
2. Create a service account and grant its email **Full** permission on the
   intended, already verified Search Console property.
3. Configure GitHub-to-Google Workload Identity Federation following the
   [official authentication action setup](https://github.com/google-github-actions/auth#workload-identity-federation-through-a-service-account).
   Restrict the provider to `keikai/doc` and the default branch. Grant the GitHub
   identity `roles/iam.workloadIdentityUser` on this service account.
4. Set these three GitHub repository **Actions variables** together:

   | Variable | Value |
   |---|---|
   | `GSC_SITE_URL` | The exact Search Console property, e.g. `https://doc.keikai.io/` (including trailing slash) or your existing `sc-domain:keikai.io` property |
   | `GSC_WORKLOAD_IDENTITY_PROVIDER` | `projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL/providers/PROVIDER` |
   | `GSC_SERVICE_ACCOUNT` | The service account email |

No long-lived Google key is stored in the repository. The workflow obtains a
short-lived access token with the `webmasters` scope. Leave all three variables
empty to run only the public discovery checks; partial configuration fails with
an actionable message.

After setup, run the workflow manually once with `submit_sitemap` checked. On
subsequent Pages events it submits the same sitemap URL and reads the index
status of each guide. Daily runs inspect status without resubmitting. Repeated
submission is optional convenience; it is not necessary to register each new
article individually.

Use the summary to distinguish sitemap discovery from Google's index status.
For a guide that is not indexed, follow the returned URL Inspection link to
investigate in Search Console. The inspection API is read-only and shows Google's
stored state, which can lag behind publication. This automation does not request
individual-URL indexing. Google's Indexing API is for supported job-posting and
livestream pages, not ordinary guides. The old unauthenticated sitemap ping API
is deprecated and is not used.

## Run locally

```sh
python3 -m pip install -r scripts/seo-requirements.txt
python3 -m unittest discover -s scripts -p 'test_guide_discovery.py'
python3 scripts/guide-discovery.py audit --output /tmp/guide-discovery.json
```

For a live Google check, supply a short-lived OAuth access token in the
`GSC_ACCESS_TOKEN` environment variable and run:

```sh
python3 scripts/guide-discovery.py search-console \
  --report /tmp/guide-discovery.json \
  --site-url 'https://doc.keikai.io/' --submit-sitemap
```

Use your actual property identifier. Do not put an access token in the command
line or commit it to a file.

References:

- [Google: build and submit a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- [Search Console sitemap submission API](https://developers.google.com/webmaster-tools/v1/sitemaps/submit)
- [Search Console URL Inspection API](https://developers.google.com/webmaster-tools/v1/urlInspection.index/inspect)
- [GitHub Pages build event](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#page_build)
