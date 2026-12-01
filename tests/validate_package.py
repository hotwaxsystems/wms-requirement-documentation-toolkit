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
    manifests = {}
    for name in ('plugin.json', '.claude-plugin/plugin.json', '.codex-plugin/plugin.json',
                 '.cursor-plugin/plugin.json', '.antigravity-plugin/plugin.json'):
        try:
            data = json.loads((root / name).read_text())
            manifests[name] = data
            if data.get('name') != 'wms-requirement-documentation-toolkit':
                errors.append(f'{name}: plugin name mismatch')
            if not re.fullmatch(r'\d+\.\d+\.\d+', data.get('version', '')):
                errors.append(f'{name}: missing or invalid plugin version')
            if data.get('license') != 'Apache-2.0':
                errors.append(f'{name}: license must match LICENSE')
        except (OSError, ValueError) as exc:
            errors.append(f'Unreadable plugin manifest {name}: {exc}')
    for name, data in manifests.items():
        if data.get('version') != manifests.get('plugin.json', {}).get('version'):
            errors.append(f'{name}: version mismatch with portable manifest')
        if 'skills' in data:
            paths = data['skills']
            paths = [paths] if isinstance(paths, str) else paths
            if not isinstance(paths, list) or any(not isinstance(p, str) for p in paths):
                errors.append(f'{name}: invalid declared skill paths')
                continue
            for target in paths:
                resolved = (root / target).resolve()
                if not resolved.is_relative_to(root):
                    errors.append(f'{name}: skill path outside package: {target}')
                elif not target.startswith('./') or not resolved.is_dir():
                    errors.append(f'{name}: invalid or missing skill path: {target}')
                elif not any(resolved.rglob('SKILL.md')):
                    errors.append(f'{name}: declared skill path contains no skills: {target}')

    inline = manifests.get('plugin.json', {}).get('extensions', {}).get('com.openai', {})
    compat = manifests.get('.codex-plugin/plugin.json', {})
    if inline.get('interface') != compat.get('interface'):
        errors.append('Codex presentation mismatch between inline and compatibility manifests')

    for name in ('.agents/plugins/marketplace.json', '.claude-plugin/marketplace.json'):
        try:
            market = json.loads((root / name).read_text())
            entries = market.get('plugins', [])
            if len(entries) != 1 or entries[0].get('name') != 'wms-requirement-documentation-toolkit':
                errors.append(f'{name}: missing toolkit marketplace entry')
            for entry in entries:
                if 'version' in entry and entry['version'] != manifests.get('plugin.json', {}).get('version'):
                    errors.append(f'{name}: marketplace version mismatch with plugin')
                source = entry.get('source')
                target = source.get('path') if isinstance(source, dict) else source
                if not isinstance(target, str) or not target.startswith('./'):
                    errors.append(f'{name}: invalid marketplace path')
                elif (root / target).resolve() != root:
                    errors.append(f'{name}: marketplace path must target this plugin root')
        except (OSError, ValueError) as exc:
            errors.append(f'Unreadable marketplace {name}: {exc}')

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
        ui_path = path.parent / 'agents/openai.yaml'
        try:
            ui = ui_path.read_text()
            for key in ('display_name', 'short_description', 'default_prompt'):
                value = re.search(r'^  ' + key + r': "(.+)"$', ui, re.M)
                if not value:
                    errors.append(f'{name}: openai.yaml missing quoted {key}')
                elif key == 'short_description' and not 25 <= len(value[1]) <= 64:
                    errors.append(f'{name}: openai.yaml short_description length')
                elif key == 'default_prompt' and '$' + name not in value[1]:
                    errors.append(f'{name}: openai.yaml prompt must name skill')
        except OSError:
            errors.append(f'{name}: missing agents/openai.yaml')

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
