import json
from pathlib import Path
import unittest

KIT = Path(__file__).resolve().parents[1]


class McpExamplesTest(unittest.TestCase):
    def test_playwright_mcp_template_is_valid_and_credential_free(self):
        template_path = KIT / 'mcp' / 'playwright-mcp.json'
        raw = template_path.read_text(encoding='utf-8')
        data = json.loads(raw)

        servers = data['mcpServers']
        self.assertEqual(servers['proxylane'], {
            'type': 'http',
            'url': 'https://proxylane.dev/mcp',
        })

        playwright = servers['playwright']
        self.assertEqual(playwright['command'], 'npx')
        self.assertIn('--proxy-server=http://<PROXY_HOST>:<PROXY_PORT>', playwright['args'])
        for arg in playwright['args']:
            if arg.startswith('--proxy-server='):
                self.assertNotIn('@', arg)

        env = playwright['env']
        self.assertEqual(env['PROXY_SERVER'], 'http://<PROXY_HOST>:<PROXY_PORT>')
        self.assertEqual(env['PROXY_USERNAME'], '${PROXY_USERNAME}')
        self.assertEqual(env['PROXY_PASSWORD'], '${PROXY_PASSWORD}')
        self.assertIn('127.0.0.1', env['NO_PROXY'])
        self.assertNotIn('.proxylane.local', raw)

    def test_mcp_readme_and_root_readme_document_oauth_and_links(self):
        mcp_readme = (KIT / 'mcp' / 'README.md').read_text(encoding='utf-8')
        root_readme = (KIT / 'README.md').read_text(encoding='utf-8')

        for required in (
            'claude mcp add --scope user --transport http proxylane https://proxylane.dev/mcp',
            'codex mcp add proxylane --url https://proxylane.dev/mcp && codex mcp login proxylane',
            'https://proxylane.dev/integrations',
            'https://proxylane.dev/tools/proxy-config-generator',
            'https://proxylane.dev/blog/playwright-mcp-proxy',
            'playwright-mcp.json',
        ):
            self.assertIn(required, mcp_readme)

        self.assertIn('mcp/README.md', root_readme)
        self.assertIn('mcp/playwright-mcp.json', root_readme)


if __name__ == '__main__':
    unittest.main()
