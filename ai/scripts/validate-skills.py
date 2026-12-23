#!/usr/bin/env python3
"""Validate portable skill bodies and their bundled Markdown references (stdlib)."""
import argparse
from pathlib import Path
import re
import sys
from urllib.parse import unquote

DEPENDENCIES = re.compile(
    r'\b(?:AskUserQuestion|WebSearch|WebFetch|TodoWrite|EnterPlanMode|ExitPlanMode)\b'
    r'|\b(?:Agent|Task|Skill|Read|Write|Edit) tool\b'
    r'|(?:~|\$HOME|/Users/[^/\s`]+|/home/[^/\s`]+)/\.(?:claude|codex)/'
    r'|\b(?:call|invoke|run) the built-in\b', re.I
)
LINK = re.compile(r'(?<!!)\[[^\]\n]+\]\(([^)\n]+)\)')


def validate(root, selected=None):
    errors = []
    folders = [root / selected] if selected else sorted(p for p in root.iterdir() if p.is_dir())
    for folder in folders:
        entry = folder / 'SKILL.md'
        if not entry.is_file():
            errors.append(f'{entry}: missing SKILL.md')
            continue
        content = entry.read_text()
        if '../../SKILL-RUNTIME.md' not in content and 'references/skill-runtime.md' not in content:
            errors.append(f'{entry}: missing interaction and capability contract link')
        # Inspect references too. The shared runtime is maintained separately and
        # may describe optional provider adapters; it is never imported upstream.
        for path in sorted(folder.rglob('*.md')):
            if path.name == 'skill-runtime.md':
                continue
            text = path.read_text()
            lines = text.splitlines()
            frontmatter = bool(lines and lines[0] == '---')
            fenced = False
            for number, line in enumerate(lines, 1):
                if number == 1 and frontmatter:
                    continue
                if frontmatter:
                    if line == '---':
                        frontmatter = False
                    continue
                match = DEPENDENCIES.search(line)
                if match:
                    errors.append(f'{path}:{number}: provider dependency {match.group()!r}; describe a capability with a fallback')
                if line.lstrip().startswith(('```', '~~~')):
                    fenced = not fenced
                    continue
                if fenced:
                    continue
                for match in LINK.finditer(line):
                    dest = match.group(1).strip().split(' "', 1)[0].strip('<>')
                    if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', dest) or dest.startswith('#'):
                        continue
                    dest = unquote(dest.split('#', 1)[0])
                    # Templates use placeholders rather than actual local links.
                    if not dest or any(c in dest for c in '<>{}'):
                        continue
                    if not (path.parent / dest).is_file():
                        errors.append(f'{path}:{number}: broken local link {dest!r}')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('--skill', help='Validate only this installed skill; ignore unmanaged siblings')
    args = parser.parse_args()
    errors = validate(args.root, args.skill)
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print(f'Portable skill checks passed: {args.skill or args.root}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
