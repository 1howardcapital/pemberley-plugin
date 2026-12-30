"""What must stay true of the plugin, whoever changes it."""

import json
import pathlib
import re
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGIN = ROOT / 'plugins' / 'pemberley'
SERVER = 'https://api.pemberley.ai/mcp/claude'
# Every place the plugin's own files may link to.
HOSTS = {'pemberley.ai', 'api.pemberley.ai', 'github.com'}


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def tracked():
    """The files git holds, each with its mode."""
    listed = subprocess.run(
        ['git', 'ls-files', '--stage', '-z'],
        cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout
    for line in filter(None, listed.split('\0')):
        facts, name = line.split('\t', 1)
        yield facts.split()[0], name


class Plugin(unittest.TestCase):
    def setUp(self):
        self.manifest = read(PLUGIN / '.claude-plugin' / 'plugin.json')

    def test_it_connects_to_pemberley_and_nowhere_else(self):
        self.assertEqual(
            read(PLUGIN / '.mcp.json'),
            {'mcpServers': {'pemberley': {'type': 'http', 'url': SERVER}}},
        )

    def test_it_is_text_and_one_picture_and_runs_nothing(self):
        # A new file here is something put on people's computers: add it to
        # this list only with that in mind.
        self.assertEqual(
            {
                name.removeprefix('plugins/pemberley/')
                for _, name in tracked()
                if name.startswith('plugins/')
            },
            {
                '.claude-plugin/icon.png',
                '.claude-plugin/plugin.json',
                '.mcp.json',
                'LICENSE',
                'README.md',
                'skills/marketing/SKILL.md',
            },
        )
        self.assertEqual(
            set(self.manifest),
            {
                'name', 'version', 'description', 'author', 'homepage',
                'repository', 'license', 'keywords', 'icon',
                'privacyPolicyUrl',
            },
        )

    def test_the_skill_runs_no_command_and_asks_for_no_permission(self):
        skill = (PLUGIN / 'skills/marketing/SKILL.md').read_text('utf-8')
        _, front, body = skill.split('---\n', 2)
        self.assertEqual(
            [line.split(':')[0] for line in front.splitlines()],
            ['description'],
        )
        self.assertNotIn('!`', body)

    def test_its_text_holds_no_command_and_its_skill_no_address(self):
        # Claude's directory refuses a plugin for these words anywhere in its
        # files, however harmless. What needs them goes in the repository's
        # README. An address in the skill can hold up a later version.
        refused = re.compile(
            r'install|npm|npx|\bpip|\buvx?\b|brew|curl|wget|\bbash\b|\bshell\b'
            r'|\bscript|\bhook|claude plugin|start claude|(?<!\S)`?/[a-z]'
            r'|```|~~~|\$\{?\w|(?<!\S)--?[a-z]|&#?\w+;'
            r'|\.mcp\.json|settings\.json|claude\.md|agents\.md|\.env\b',
            re.IGNORECASE,
        )
        for path in PLUGIN.rglob('*'):
            if path.suffix not in {'.md', '.json'}:
                continue
            with self.subTest(file=path.name):
                text = path.read_text('utf-8')
                self.assertEqual(refused.findall(text), [])
        skill = (PLUGIN / 'skills/marketing/SKILL.md').read_text('utf-8')
        self.assertEqual(re.findall(r'https?:|\b\w+\.[a-z]{2,}\b', skill), [])

    def test_it_links_only_to_known_places_over_https(self):
        for path in PLUGIN.rglob('*'):
            if path.suffix not in {'.md', '.json'}:
                continue
            for scheme, host in re.findall(
                r'\b([a-z]+)://([^/\s)"`>]+)', path.read_text('utf-8')
            ):
                with self.subTest(file=path.name, host=host):
                    self.assertEqual(scheme, 'https')
                    self.assertIn(host, HOSTS)

    def test_no_link_file_program_or_hidden_character(self):
        for mode, name in tracked():
            with self.subTest(file=name):
                # Not a symbolic link, a submodule or an executable.
                self.assertEqual(mode, '100644')
                if name.endswith('.png'):
                    self.assertTrue(
                        (ROOT / name).read_bytes().startswith(b'\x89PNG')
                    )
                    continue
                text = (ROOT / name).read_text('utf-8')
                self.assertEqual(
                    [c for c in text if not c.isprintable() and c != '\n'],
                    [],
                )

    def test_the_marketplace_offers_this_plugin(self):
        shop = read(ROOT / '.claude-plugin' / 'marketplace.json')
        [offered] = shop['plugins']
        self.assertEqual(offered['name'], self.manifest['name'])
        self.assertEqual(offered['source'], './plugins/pemberley')
        self.assertEqual(offered['description'], self.manifest['description'])

    def test_the_version_has_its_notes(self):
        version = self.manifest['version']
        self.assertRegex(version, r'^\d+\.\d+\.\d+$')
        changes = (ROOT / 'CHANGELOG.md').read_text('utf-8')
        self.assertIn(f'\n## {version}\n', changes)

    def test_the_licence_goes_with_it(self):
        self.assertEqual(
            (ROOT / 'LICENSE').read_text('utf-8'),
            (PLUGIN / 'LICENSE').read_text('utf-8'),
        )
        self.assertEqual(self.manifest['license'], 'MIT')


class Workflows(unittest.TestCase):
    def test_every_action_is_fixed_to_an_exact_commit(self):
        for path in (ROOT / '.github' / 'workflows').glob('*.yml'):
            text = path.read_text('utf-8')
            for used in re.findall(r'\buses:\s*(\S+)', text):
                with self.subTest(file=path.name, action=used):
                    self.assertRegex(used, r'@[0-9a-f]{40}$')

    def test_every_workflow_starts_with_read_only_access(self):
        for path in (ROOT / '.github' / 'workflows').glob('*.yml'):
            with self.subTest(file=path.name):
                self.assertIn(
                    '\npermissions:\n  contents: read\n\n',
                    path.read_text('utf-8'),
                )


if __name__ == '__main__':
    unittest.main()
