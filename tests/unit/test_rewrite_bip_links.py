import unittest

from tools.rewrite_bip_links import BIP_DIR, rewire


class PackageLinksTest(unittest.TestCase):
  def test_relative_asset_destinations(self):
    for source, expected in (
        ('[`state.md`](./docs/state.md)', f'[`state.md`](./{BIP_DIR}/docs/state.md)'),
        ('[code](<impl/module.py>)', f'[code](<{BIP_DIR}/impl/module.py>)'),
        ('[figure]: img/key.svg "Key"', f'[figure]: {BIP_DIR}/img/key.svg "Key"'),
        ('<img src="./img/key.svg">', f'<img src="./{BIP_DIR}/img/key.svg">'),
        ("<a href='docs/state.md'>", f"<a href='{BIP_DIR}/docs/state.md'>"),
        ('[parent](../docs/state.md)', '[parent](../docs/state.md)'),
        ('[absolute](/img/key.svg)', '[absolute](/img/key.svg)'),
    ):
      with self.subTest(source=source):
        self.assertEqual(rewire(source), expected)
        self.assertEqual(rewire(expected), expected)

  def test_code_spans_beside_links(self):
    literal = '`[code](impl/file.py)` and ``<img src="img/`.svg">``'
    self.assertEqual(
      rewire(f'{literal} and [guide](docs/state.md)'),
      f'{literal} and [guide]({BIP_DIR}/docs/state.md)',
    )

  def test_fences_preserve_literal_links(self):
    example = (
      '````py\ntext = "[guide](docs/state.md)"\n```\n'
      '<img src="img/key.svg">\n````\n'
      '  ~~~\n[guide]: ./docs/state.md\n  ~~~~\n'
    )
    self.assertEqual(
      rewire(example + '[code](impl/file.py)'),
      example + f'[code]({BIP_DIR}/impl/file.py)',
    )

  def test_escaped_and_unmatched_backticks(self):
    link = '[guide](docs/state.md)'
    packaged = f'[guide]({BIP_DIR}/docs/state.md)'
    for prefix in (r'\` ', '`` ', r'\`'):
      with self.subTest(prefix=prefix):
        self.assertEqual(
          rewire(f'{prefix}{link} `{link}`'),
          f'{prefix}{packaged} `{link}`',
        )
    # An escaped backslash leaves the next backtick free to open a span.
    self.assertEqual(rewire(rf'\\`{link}` {link}'), rf'\\`{link}` {packaged}')
    self.assertEqual(rewire(rf'\``{link}` {link}'), rf'\``{link}` {packaged}')
