"""Dependency-free checks for this toolkit's distributable text resources.

This deliberately validates the two simple frontmatter fields used here, not the
complete YAML or agent-plugin schemas. Behavioral testing is a separate step.
"""

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

SKILLS = ('wms-requirement-discovery', 'creating-wms-requirement-documents')


def validate(root):
    root = Path(root).resolve()
    errors = []
    for name in ('README.md', 'LICENSE', 'NOTICE'):
        if not (root / name).is_file():
            errors.append(f'Missing {name}')
    manifest = root / '.claude-plugin/plugin.json'
    try:
        data = json.loads(manifest.read_text())
        if data.get('name') != 'wms-requirement-documentation-toolkit':
            errors.append('Plugin name mismatch')
        if not re.fullmatch(r'\d+\.\d+\.\d+', data.get('version', '')):
            errors.append('Missing or invalid plugin version')
        if data.get('license') != 'Apache-2.0':
            errors.append('Plugin license must match LICENSE')
    except (OSError, ValueError) as exc:
        errors.append(f'Unreadable plugin manifest: {exc}')

    for name in SKILLS:
        path = root / 'skills' / name / 'SKILL.md'
        try:
            text = path.read_text()
        except OSError:
            errors.append(f'Missing {path.relative_to(root)}')
            continue
        match = re.match(r'\A---\n(.*?)\n---\n', text, re.S)
        if not match:
            errors.append(f'{name}: missing frontmatter')
            continue
        fields = dict(re.findall(r'^(name|description):\s*(.+)$', match[1], re.M))
        if fields.get('name') != name:
            errors.append(f'{name}: frontmatter name mismatch')
        if not fields.get('description', '').startswith('Use when '):
            errors.append(f'{name}: description needs a use trigger')
        if re.search(r'\b(?:TODO|TBD|FIXME)\b', text):
            errors.append(f'{name}: unfinished scaffold')

    for path in root.rglob('*.md'):
        if '.git' in path.parts:
            continue
        for link in re.findall(r'\[[^\]]*\]\(([^)]+)\)', path.read_text()):
            target = link.split('#', 1)[0]
            if not target or re.match(r'[a-zA-Z][a-zA-Z0-9+.-]*:', target):
                continue
            resolved = (path.parent / unquote(target)).resolve()
            if not resolved.is_relative_to(root):
                errors.append(f'{path.relative_to(root)}: resource outside package: {link}')
            elif not resolved.exists():
                errors.append(f'{path.relative_to(root)}: missing reference: {link}')
    return errors


if __name__ == '__main__':
    problems = validate(Path(__file__).resolve().parents[1])
    if problems:
        print('\n'.join(problems), file=sys.stderr)
        sys.exit(1)
    print('Package checks passed: manifest, skill frontmatter and local resources.')
