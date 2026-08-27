# unicode-scout

[한국어](README.md)

Inspect Unicode code points, names, categories, and combining classes.

A small, dependency-free Python command-line tool that does one job well:
**inspect Unicode**.

## Highlights

- Focused CLI with predictable text output
- Python standard library only at runtime
- Importable core functions for reuse in scripts
- Unit tests and GitHub Actions CI

## Requirements

Python 3.11 or newer.

## Install

~~~bash
git clone https://github.com/Kwondh0321/unicode-scout.git
cd unicode-scout
python -m pip install .
~~~

For an isolated command-line installation, pipx install . also works.

## Quick start

~~~bash
unicode-scout 'A한́'
~~~

Run unicode-scout --help for every option.

## Development

~~~bash
python -m unittest discover -s tests -v
python unicode_scout.py --help
~~~

## Scope

This repository intentionally stays small. It favors transparent behavior,
standard formats, and composability with shell pipelines over a large
dependency tree or an interactive interface.

## License

MIT
