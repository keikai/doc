#!/usr/bin/env python3
"""Audit published Axyra guides; optionally submit/inspect them in Search Console."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import time
from urllib.parse import quote, urljoin, urlsplit
from urllib.request import Request, urlopen
from urllib.robotparser import RobotFileParser
import xml.etree.ElementTree as ET

import yaml

ROOT = Path(__file__).resolve().parents[1]
USER_AGENT = 'AxyraGuideDiscovery/1.0'


def request(url, *, token=None, data=None, method=None):
    headers = {'User-Agent': USER_AGENT, 'Cache-Control': 'no-cache'}
    if token:
        headers['Authorization'] = 'Bearer ' + token
    if data is not None:
        headers['Content-Type'] = 'application/json'
        data = json.dumps(data).encode()
    with urlopen(Request(url, headers=headers, data=data, method=method), timeout=25) as response:
        return response.status, response.url, response.headers, response.read()


def guide_urls(root, base):
    urls = []
    for path in sorted((root / 'axyra/sheets').glob('*/guides/*.md')):
        parts = path.read_text().split('---', 2)
        if len(parts) != 3 or parts[0].strip():
            raise ValueError(f'Missing front matter: {path}')
        meta = yaml.safe_load(parts[1]) or {}
        if meta.get('published') is False or meta.get('sitemap') is False:
            continue
        permalink = meta.get('permalink')
        if not isinstance(permalink, str) or not permalink.startswith('/'):
            raise ValueError(f'Missing absolute permalink: {path}')
        url = urljoin(base + '/', permalink)
        if urlsplit(url).netloc != urlsplit(base).netloc:
            raise ValueError(f'Unexpected permalink host: {path}')
        urls.append(url)
    if not urls or len(urls) != len(set(urls)):
        raise ValueError('No guide URLs found, or duplicate permalinks')
    return urls


def sitemap_urls(url, seen=None):
    seen = set() if seen is None else seen
    if url in seen:
        raise ValueError('Sitemap cycle')
    seen.add(url)
    _, _, _, body = request(url)
    root = ET.fromstring(body)
    ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
    if root.tag == '{' + ns['s'] + '}urlset':
        return {node.text.strip() for node in root.findall('s:url/s:loc', ns) if node.text}
    if root.tag != '{' + ns['s'] + '}sitemapindex':
        raise ValueError('Response is not a sitemap urlset or sitemapindex')
    result = set()
    for node in root.findall('s:sitemap/s:loc', ns):
        child = (node.text or '').strip()
        if urlsplit(child).netloc != urlsplit(url).netloc:
            raise ValueError('Unexpected external sitemap host')
        result.update(sitemap_urls(child, seen))
    return result


class PageMetadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonicals = []
        self.robots = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'link' and 'canonical' in attrs.get('rel', '').lower().split():
            self.canonicals.append(attrs.get('href', ''))
        if tag == 'meta' and attrs.get('name', '').lower() in {'robots', 'googlebot'}:
            self.robots.append(attrs.get('content', ''))


def blocked(directives):
    return bool(re.search(r'\b(noindex|none)\b', ' '.join(directives), re.I))


def check_page(url, listed, robots):
    errors = []
    if url not in listed:
        errors.append('missing from sitemap')
    if not robots.can_fetch('Googlebot', url):
        errors.append('robots.txt blocks Googlebot')
    try:
        status, final, headers, body = request(url)
        if status != 200 or final != url:
            errors.append(f'expected direct HTTP 200; received {status} at {final}')
        if 'text/html' not in headers.get('Content-Type', '').lower():
            errors.append('response is not HTML')
        metadata = PageMetadata()
        metadata.feed(body.decode('utf-8'))
        canonical = [urljoin(final, value) for value in metadata.canonicals]
        if canonical != [url]:
            errors.append('canonical URL is missing, duplicated, or different')
        directives = list(metadata.robots)
        for value in headers.get_all('X-Robots-Tag', []):
            # Ignore directives explicitly scoped to another crawler.
            if ':' not in value or value.lower().startswith('googlebot:'):
                directives.append(value)
        if blocked(directives):
            errors.append('noindex directive present')
    except Exception as error:
        errors.append(f'fetch failed: {type(error).__name__}: {error}')
    return {'url': url, 'errors': errors}


def save_report(report, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2) + '\n')


def summary(text):
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as stream:
            stream.write(text + '\n')


def audit(args):
    base = args.base_url.rstrip('/')
    urls = guide_urls(args.root, base)
    report = {'base_url': base, 'sitemap': base + '/sitemap.xml', 'passed': False,
              'google_index_status': 'not checked', 'pages': []}
    try:
        for attempt in range(args.attempts):
            try:
                listed = sitemap_urls(report['sitemap'])
                _, _, _, body = request(base + '/robots.txt')
                robots_text = body.decode('utf-8')
                robots = RobotFileParser()
                robots.parse(robots_text.splitlines())
                declared = [line.split(':', 1)[1].strip() for line in robots_text.splitlines()
                            if line.lower().startswith('sitemap:')]
                if report['sitemap'] not in declared:
                    raise ValueError('robots.txt does not declare the sitemap')
                with ThreadPoolExecutor(max_workers=6) as pool:
                    pages = list(pool.map(lambda url: check_page(url, listed, robots), urls))
                report['pages'] = pages
                report['passed'] = all(not page['errors'] for page in pages)
                report.pop('error', None)
            except Exception as error:
                report['error'] = f'{type(error).__name__}: {error}'
                report['passed'] = False
            save_report(report, args.output)
            print(f'Attempt {attempt + 1}: {len(urls)} guides, '
                  f'{"PASS" if report["passed"] else "not ready"}', flush=True)
            if report['passed']:
                break
            if attempt + 1 < args.attempts:
                time.sleep(args.retry_delay)
    finally:
        save_report(report, args.output)
        summary(f'## Guide discovery\n\n{len(urls)} guides: '
                f'{"PASS" if report["passed"] else "FAIL"}. '
                'Checked live HTML, sitemap, robots.txt, canonical URLs, and noindex directives.\n\n'
                'Google indexing has not been confirmed by these checks.')
    for page in report['pages']:
        if page['errors']:
            print(page['url'] + ': ' + '; '.join(page['errors']))
    if 'error' in report:
        print(report['error'])
    return 0 if report['passed'] else 1


def search_console(args):
    report = json.loads(args.report.read_text())
    if not report['passed']:
        raise ValueError('Search Console step requires a successful live audit')
    token = os.environ.get('GSC_ACCESS_TOKEN')
    if not token:
        raise ValueError('GSC_ACCESS_TOKEN is required')
    if args.submit_sitemap:
        url = ('https://www.googleapis.com/webmasters/v3/sites/' + quote(args.site_url, safe='')
               + '/sitemaps/' + quote(report['sitemap'], safe=''))
        request(url, method='PUT', token=token)
        summary('Sitemap submitted through the Search Console API. This does not request '
                'or guarantee indexing of individual articles.')
    # This API reports Google's existing index state; it cannot request indexing.
    results = []
    for page in report['pages']:
        _, _, _, body = request('https://searchconsole.googleapis.com/v1/urlInspection/index:inspect',
                               method='POST', token=token,
                               data={'inspectionUrl': page['url'], 'siteUrl': args.site_url})
        result = json.loads(body).get('inspectionResult', {})
        state = result.get('indexStatusResult', {})
        results.append({'url': page['url'], 'verdict': state.get('verdict', 'UNKNOWN'),
                        'coverageState': state.get('coverageState', 'UNKNOWN'),
                        'lastCrawlTime': state.get('lastCrawlTime'),
                        'inspectionResultLink': result.get('inspectionResultLink')})
    report['google_index_status'] = results
    save_report(report, args.report)
    rows = ['## Google index status', '', '| URL | Verdict | Coverage |', '|---|---|---|']
    for result in results:
        coverage = result['coverageState'].replace('|', '\\|').replace('\n', ' ')
        rows.append(f'| {result["url"]} | {result["verdict"]} | {coverage} |')
    summary('\n'.join(rows))
    print(f'Inspected {len(results)} guides in Search Console; report saved.')
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    check = commands.add_parser('audit')
    check.add_argument('--root', type=Path, default=ROOT)
    check.add_argument('--base-url', default='https://doc.keikai.io')
    check.add_argument('--output', type=Path, required=True)
    check.add_argument('--attempts', type=int, default=1)
    check.add_argument('--retry-delay', type=int, default=45)
    check.set_defaults(run=audit)
    google = commands.add_parser('search-console')
    google.add_argument('--report', type=Path, required=True)
    google.add_argument('--site-url', required=True)
    google.add_argument('--submit-sitemap', action='store_true')
    google.set_defaults(run=search_console)
    args = parser.parse_args()
    if args.command == 'audit' and (args.attempts < 1 or args.retry_delay < 0):
        parser.error('attempts must be positive and retry-delay cannot be negative')
    try:
        return args.run(args)
    except Exception as error:
        # Do not print request headers, access tokens, or credential files.
        print(f'ERROR: {type(error).__name__}: {error}')
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
