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
        for name in ('wms-requirement-discovery', 'creating-wms-requirement-documents'):
            folder = root / 'skills' / name
            folder.mkdir(parents=True)
            (folder / 'SKILL.md').write_text(
                f'---\nname: {name}\ndescription: Use when warehouse requirements need review.\n---\n\n# Skill\n')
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


if __name__ == '__main__':
    unittest.main()
