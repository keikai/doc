"""Regression checks for failures that should stop publication verification."""
from email.message import Message
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.robotparser import RobotFileParser

spec = importlib.util.spec_from_file_location('discovery', Path(__file__).with_name('guide-discovery.py'))
discovery = importlib.util.module_from_spec(spec)
spec.loader.exec_module(discovery)
URL = 'https://doc.keikai.io/axyra/sheets/java/guides/example'


class DiscoveryTest(unittest.TestCase):
    def check(self, *, html=None, headers=None, sitemap=True, robots='User-agent: *\nAllow: /', final=URL):
        headers = headers or Message()
        headers['Content-Type'] = 'text/html; charset=utf-8'
        html = html or f'<link href="{URL}" rel="canonical">'
        rules = RobotFileParser()
        rules.parse(robots.splitlines())
        with patch.object(discovery, 'request', return_value=(200, final, headers, html.encode())):
            return discovery.check_page(URL, {URL} if sitemap else set(), rules)['errors']

    def test_published_page_with_matching_canonical(self):
        self.assertEqual([], self.check())

    def test_missing_sitemap_entry_fails_even_when_page_loads(self):
        self.assertIn('missing from sitemap', self.check(sitemap=False))

    def test_noindex_in_meta_and_headers(self):
        html = f'<link rel="canonical" href="{URL}"><meta content="none" name="googlebot">'
        self.assertIn('noindex directive present', self.check(html=html))
        headers = Message()
        headers['X-Robots-Tag'] = 'googlebot: noindex'
        self.assertIn('noindex directive present', self.check(headers=headers))

    def test_robots_restriction_fails(self):
        self.assertIn('robots.txt blocks Googlebot', self.check(robots='User-agent: Googlebot\nDisallow: /axyra/'))

    def test_wrong_canonical_and_redirect_fail(self):
        self.assertTrue(self.check(html='<link rel="canonical" href="https://doc.keikai.io/">'))
        self.assertTrue(self.check(final=URL + '/other'))

    def test_access_denied_is_not_reported_as_indexable(self):
        rules = RobotFileParser()
        rules.parse(['User-agent: *', 'Allow: /'])
        with patch.object(discovery, 'request', side_effect=HTTPError(URL, 403, 'Forbidden', {}, None)):
            errors = discovery.check_page(URL, {URL}, rules)['errors']
        self.assertTrue(any('403' in error for error in errors))

    def test_source_noindex_is_still_checked_but_explicit_opt_out_is_not(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            directory = root / 'axyra/sheets/java/guides'
            directory.mkdir(parents=True)
            (directory/'page.md').write_text('---\npermalink: /axyra/sheets/java/guides/example\nnoindex: true\n---\n')
            (directory/'draft.md').write_text('---\npermalink: /draft\npublished: false\n---\n')
            (directory/'private.md').write_text('---\npermalink: /private\nsitemap: false\n---\n')
            self.assertEqual([URL], discovery.guide_urls(root, 'https://doc.keikai.io'))

    def test_sitemap_index_resolves_child_sitemap(self):
        index = b'<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><sitemap><loc>https://doc.keikai.io/child.xml</loc></sitemap></sitemapindex>'
        child = f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{URL}</loc></url></urlset>'.encode()
        with patch.object(discovery, 'request', side_effect=[(200, '', {}, index), (200, '', {}, child)]):
            self.assertEqual({URL}, discovery.sitemap_urls('https://doc.keikai.io/sitemap.xml'))

    def test_google_submission_and_inspection_are_separate_requests(self):
        from argparse import Namespace
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)/'report.json'
            path.write_text(json.dumps({'passed': True, 'sitemap': 'https://doc.keikai.io/sitemap.xml', 'pages': [{'url': URL, 'errors': []}]}))
            response = json.dumps({'inspectionResult': {'indexStatusResult': {'verdict': 'NEUTRAL', 'coverageState': 'Discovered - currently not indexed'}}}).encode()
            with patch.dict('os.environ', {'GSC_ACCESS_TOKEN': 'test-token'}), patch.object(discovery, 'summary'), patch.object(discovery, 'request', return_value=(200, '', {}, response)) as request:
                discovery.search_console(Namespace(report=path, site_url='sc-domain:keikai.io', submit_sitemap=False))
                self.assertEqual(1, request.call_count)
                self.assertEqual('POST', request.call_args.kwargs['method'])
                self.assertEqual('NEUTRAL', json.loads(path.read_text())['google_index_status'][0]['verdict'])
                discovery.search_console(Namespace(report=path, site_url='sc-domain:keikai.io', submit_sitemap=True))
                self.assertEqual('PUT', request.call_args_list[1].kwargs['method'])
                self.assertIn('sc-domain%3Akeikai.io', request.call_args_list[1].args[0])


if __name__ == '__main__':
    unittest.main()
