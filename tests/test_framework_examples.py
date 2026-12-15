import ast
import json
from pathlib import Path
import subprocess
import unittest

KIT = Path(__file__).resolve().parents[1]


class FrameworkExamplesTest(unittest.TestCase):
    PYTHON_EXAMPLES = (
        'curl_cffi_ja4.py',
        'camoufox_geoip.py',
        'patchright_stealth.py',
        'scrapling_stealthy.py',
        'crawl4ai_rag_markdown.py',
    )

    def test_python_framework_examples_parse_and_stay_credential_free(self):
        python_readme = (KIT / 'python' / 'README.md').read_text(encoding='utf-8')
        for filename in self.PYTHON_EXAMPLES:
            path = KIT / 'python' / filename
            self.assertTrue(path.is_file(), f'Missing python/{filename}')
            source = path.read_text(encoding='utf-8')
            ast.parse(source, filename=str(path))
            self.assertNotIn('.proxylane.local', source)
            self.assertIn('Refusing to overwrite existing file', source)
            self.assertIn(filename, python_readme)

    def test_typescript_and_shell_examples_are_valid_and_documented(self):
        ts_file = KIT / 'typescript' / 'stagehand_v3_proxy.ts'
        ts_readme = (KIT / 'typescript' / 'README.md').read_text(encoding='utf-8')
        self.assertTrue(ts_file.is_file())
        ts_source = ts_file.read_text(encoding='utf-8')
        self.assertIn('localBrowserLaunchOptions', ts_source)
        self.assertIn('NO_PROXY', ts_source)
        self.assertNotIn('.proxylane.local', ts_source)
        self.assertIn('stagehand_v3_proxy.ts', ts_readme)

        setup_sh = KIT / 'mcp' / 'claude-code-setup.sh'
        self.assertTrue(setup_sh.is_file())
        check = subprocess.run(['bash', '-n', str(setup_sh)], capture_output=True, text=True)
        self.assertEqual(check.returncode, 0, check.stderr)

    def test_mcp_server_manifest_matches_official_registry_contract(self):
        manifest = json.loads((KIT / 'mcp' / 'server.json').read_text(encoding='utf-8'))
        self.assertEqual(manifest['name'], 'dev.proxylane/proxylane')
        self.assertEqual(manifest['websiteUrl'], 'https://proxylane.dev/mcp-access')
        self.assertEqual(manifest['remotes'], [
            {'type': 'streamable-http', 'url': 'https://proxylane.dev/mcp'},
        ])
        self.assertLessEqual(len(manifest['description']), 100)


if __name__ == '__main__':
    unittest.main()
