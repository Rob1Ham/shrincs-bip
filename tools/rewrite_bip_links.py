import re
from pathlib import Path

"""
`make bip-shrincs` writes the specification to `bips/bip-0363.md`, beside an
asset directory `bips/bip-0363/` which holds the files it links to.
Rewrite relative asset paths in Markdown destinations, single-line reference
definitions and quoted HTML attributes. Preserve top-level fenced blocks and
single-line code spans.

Run from the repository root.
"""

PACKAGED_DIRS = ('img', 'impl', 'docs')
BIP_DIR = 'bip-0363'
SPEC_PATH = Path('bips') / f'{BIP_DIR}.md'

# Match a whole code span first so that link syntax inside it stays literal.
regex_link = re.compile(
  r'(?P<literal>\\[\\`]'              # Escaped backslash or backtick
  r'|(?P<ticks>`+)(?!`).*?(?<!`)(?P=ticks)(?!`)'  # Complete code span
  r'|`+)'                             # Unmatched delimiter run
  r'|(?P<open>'
  r']\([ \t]*<?'                      # Inline destination
  r'|^ {0,3}\[[^\]\n]+\]:[ \t]*<?'    # Reference definition
  r'|(?<![\w-])(?:src|href)=["\']'     # Quoted HTML attribute
  r')'
  r'(?P<dot>\./)?'
  r'(?P<dir>%s)/' % '|'.join(PACKAGED_DIRS))


def rewrite_link(match: re.Match[str]) -> str:
  if match["literal"]:
    return match[0]
  return f'{match["open"]}{match["dot"] or ""}{BIP_DIR}/{match["dir"]}/'


def rewire(markdown: str) -> str:
  lines = markdown.splitlines(keepends=True)
  fence = ''
  for i, line in enumerate(lines):
    marker = re.match(r' {0,3}(`{3,}|~{3,})', line)
    if fence:
      # A closing fence repeats the opening character at least as many times.
      if marker and marker[1].startswith(fence) and not line[marker.end():].strip():
        fence = ''
    elif marker and (marker[1][0] == '~' or '`' not in line[marker.end():]):
      fence = marker[1]
    else:
      lines[i] = regex_link.sub(rewrite_link, line)
  return ''.join(lines)


if __name__ == '__main__':
  markdown = SPEC_PATH.read_text(encoding='utf-8')
  SPEC_PATH.write_text(rewire(markdown), encoding='utf-8')
