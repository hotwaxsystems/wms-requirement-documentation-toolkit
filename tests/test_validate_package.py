import json
import tempfile
import unittest
from pathlib import Path

from validate_package import validate


class PackageValidationTests(unittest.TestCase):
    def fixture(self, root):
        (root / '.claude-plugin').mkdir()
        (root / '.claude-plugin/plugin.json').write_text(json.dumps({
            'name': 'wms-requirement-documentation-toolkit', 'version': '0.1.0',
            'license': 'Apache-2.0'}))
        manifest = json.loads((root / '.claude-plugin/plugin.json').read_text())
        for folder in ('.codex-plugin', '.cursor-plugin', '.antigravity-plugin'):
            (root / folder).mkdir()
            (root / folder / 'plugin.json').write_text(json.dumps(manifest))
        (root / 'plugin.json').write_text(json.dumps(manifest))
        for folder in ('.agents/plugins', '.claude-plugin'):
            (root / folder).mkdir(parents=True, exist_ok=True)
        entry = {'name': manifest['name'], 'source': {'source': 'local', 'path': './'}}
        (root / '.agents/plugins/marketplace.json').write_text(json.dumps({
            'name': 'hotwax-wms-requirements', 'plugins': [entry]}))
        (root / '.claude-plugin/marketplace.json').write_text(json.dumps({
            'name': 'hotwax-wms-requirements', 'plugins': [{'name': manifest['name'], 'source': './'}]}))
        for name in ('wms-requirement-discovery', 'creating-wms-requirement-documents'):
            folder = root / 'skills' / name
            folder.mkdir(parents=True)
            (folder / 'SKILL.md').write_text(
                f'---\nname: {name}\ndescription: Use when warehouse requirements need review.\n---\n\n# Skill\n')
            (folder / 'agents').mkdir()
            (folder / 'agents/openai.yaml').write_text(
                'interface:\n  display_name: "Warehouse Requirements"\n'
                '  short_description: "Discover and document warehouse business needs"\n'
                f'  default_prompt: "Use ${name} for warehouse requirements."\n')
        for name in ('README.md', 'LICENSE', 'NOTICE'):
            (root / name).write_text('Package material\n')

    def test_accepts_complete_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            self.assertEqual(validate(root), [])

    def test_finds_missing_reference(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            (root / 'README.md').write_text('[Guide](missing.md)\n')
            self.assertTrue(any('missing.md' in e for e in validate(root)))

    def test_finds_name_mismatch_and_unfinished_scaffold(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            skill = root / 'skills/wms-requirement-discovery/SKILL.md'
            skill.write_text('---\nname: wrong-name\ndescription: TODO\n---\n')
            errors = validate(root)
            self.assertTrue(any('name mismatch' in e for e in errors))
            self.assertTrue(any('unfinished' in e for e in errors))

    def test_rejects_resource_outside_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            (root / 'README.md').write_text('[Secret](../outside.md)\n')
            self.assertTrue(any('outside package' in e for e in validate(root)))

    def test_requires_all_platform_manifests(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            (root / '.cursor-plugin/plugin.json').unlink()
            self.assertTrue(any('.cursor-plugin' in e for e in validate(root)))

    def test_detects_version_drift(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            path = root / '.codex-plugin/plugin.json'
            data = json.loads(path.read_text())
            data['version'] = '9.0.0'
            path.write_text(json.dumps(data))
            self.assertTrue(any('version mismatch' in e for e in validate(root)))

    def test_requires_skill_interface_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            (root / 'skills/wms-requirement-discovery/agents/openai.yaml').unlink()
            self.assertTrue(any('openai.yaml' in e for e in validate(root)))

    def test_detects_broken_marketplace_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            path = root / '.agents/plugins/marketplace.json'
            data = json.loads(path.read_text())
            data['plugins'][0]['source']['path'] = './missing'
            path.write_text(json.dumps(data))
            self.assertTrue(any('marketplace path' in e for e in validate(root)))

    def test_detects_broken_declared_skill_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            path = root / '.cursor-plugin/plugin.json'
            data = json.loads(path.read_text())
            data['skills'] = './missing-skills/'
            path.write_text(json.dumps(data))
            self.assertTrue(any('skill path' in e for e in validate(root)))

    def test_rejects_declared_skill_path_outside_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            path = root / '.codex-plugin/plugin.json'
            data = json.loads(path.read_text())
            data['skills'] = ['../outside-skills']
            path.write_text(json.dumps(data))
            self.assertTrue(any('skill path outside package' in e for e in validate(root)))

    def test_detects_marketplace_version_drift(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            path = root / '.claude-plugin/marketplace.json'
            data = json.loads(path.read_text())
            data['plugins'][0]['version'] = '9.0.0'
            path.write_text(json.dumps(data))
            self.assertTrue(any('marketplace version mismatch' in e for e in validate(root)))

    def test_detects_codex_presentation_drift(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            path = root / 'plugin.json'
            data = json.loads(path.read_text())
            data['extensions'] = {'com.openai': {'interface': {'displayName': 'Changed'}}}
            path.write_text(json.dumps(data))
            self.assertTrue(any('presentation mismatch' in e for e in validate(root)))


if __name__ == '__main__':
    unittest.main()
