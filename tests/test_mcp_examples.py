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
        self.assertEqual(playwright['args'][-2:], ['--config', '<CONFIG_PATH>'])
        self.assertNotIn('env', playwright)

        config = json.loads((KIT / 'mcp' / 'playwright-mcp-config.json').read_text(encoding='utf-8'))
        self.assertEqual(config['browser']['launchOptions']['proxy'], {
            'server': 'http://<PROXY_HOST>:<PROXY_PORT>',
            'username': '<PROXY_USERNAME>',
            'password': '<PROXY_PASSWORD>',
            'bypass': 'localhost,127.0.0.1',
        })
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
            'playwright-mcp-config.json',
        ):
            self.assertIn(required, mcp_readme)

        self.assertIn('mcp/README.md', root_readme)
        self.assertIn('mcp/playwright-mcp.json', root_readme)


if __name__ == '__main__':
    unittest.main()
