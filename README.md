<p align="center">
  <a href="https://whoisclebs.com/en/"><picture>
    <source media="(prefers-color-scheme: dark)" srcset=".template/logo-dark.svg">
    <img src=".template/logo-light.svg" width="260" alt="whoisclebs">
  </picture></a>
</p>

<h1 align="center">Python CLI template</h1>

<p align="center"><strong>Start a Python command that people run with uvx, with uv, Ruff, mypy and pytest.</strong></p>

<p align="center">
  <a href="https://github.com/whoisclebs/python-cli-template/actions/workflows/ci.yml"><img src="https://github.com/whoisclebs/python-cli-template/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2256A5" alt="MIT license"></a>
</p>

<p align="center">
  <a href="https://github.com/new?template_owner=whoisclebs&template_name=python-cli-template"><strong>Use this template</strong></a> · <a href="#start">Start</a> · <a href="#what-you-get">What you get</a> · <a href=".template/GUIDE.md">Guide</a> · <a href="https://github.com/whoisclebs/open-source-templates">Other stacks</a>
</p>

## Start

You need [uv](https://docs.astral.sh/uv/). It installs Python for you. Create the repository with the button above or with the [GitHub CLI](https://cli.github.com/):

```sh
gh repo create my-app --public --clone --template whoisclebs/python-cli-template
cd my-app
sh scripts/setup.sh
```

The [setup script](scripts/setup.sh) renames the example, replaces this README with one for your project and deletes itself. On Windows, run it in Git Bash. Then try the project:

```sh
uv run my-project Ada
```

Commit, push and run `sh scripts/github-settings.sh` to turn on the GitHub settings that a template cannot copy.

## What you get

- **No runtime dependencies.** Options come from `argparse`.
- **Runs without an installation** through `uvx`, and with `python -m`.
- **Strict types, lint and tests** on Python 3.11 to 3.14.
- **Published from CI without a token.**

## Ready for contributors

- **A clear way in:** [contribution guide](CONTRIBUTING.md), [development guide](docs/development.md), forms for bugs, ideas and questions, and a welcome on the first pull request.
- **Clear rules:** [governance](GOVERNANCE.md), [roadmap](ROADMAP.md), [code of conduct](CODE_OF_CONDUCT.md) and [private security reports](SECURITY.md).
- **Less work for you:** [Release Please](https://github.com/googleapis/release-please) writes the version and the changelog from the pull request titles, Dependabot groups the updates and `main` is protected.
- **Instructions for coding agents** in [AGENTS.md](AGENTS.md).

The [guide](.template/GUIDE.md) explains each workflow and the choices you may want to change.

## Layout

| Path | What it is |
| --- | --- |
| `src/my_project/cli.py` | Arguments, output and exit status |
| `tests/test_cli.py` | Tests |

## Contribute

Found a better default? [Open an issue](https://github.com/whoisclebs/python-cli-template/issues/new/choose) or read the [contribution guide](CONTRIBUTING.md). Files shared by every stack live in [open-source-templates](https://github.com/whoisclebs/open-source-templates).

## License

[MIT](LICENSE). Projects created from this template can use any license.
