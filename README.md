# Umamo Manual

The user manual for [Umamo](https://github.com/umamoorg/umamo), built with [Sphinx](https://www.sphinx-doc.org/) and the [Furo](https://pradyunsg.me/furo/) theme.  It is published at [docs.umamo.org](https://docs.umamo.org/).

## Building

You need Python 3.13 or newer.

```bash
make venv       # Once: creates .venv and installs requirements-dev.txt
make html       # Builds the manual into build/html
make livehtml   # Serves it on http://127.0.0.1:8000 and rebuilds whenever a file changes
make check      # Builds with warnings as errors; run this before sending a change
```

The `Makefile` uses `.venv/bin/sphinx-build`.  On Windows, `make.bat` does the same with `.venv\Scripts\sphinx-build.exe`.

## Publishing

The workflow in `.github/workflows/pages.yml` runs `make site` on every pull request.  A push to `master` runs the same build and publishes `build/site` to GitHub Pages, which serves it at [docs.umamo.org](https://docs.umamo.org/).  A build that fails will not be deployed.  To publish again without a new commit, run the workflow on `master` from the repository's Actions tab, or run `gh workflow run pages.yml --ref master`.

`make site` runs `publish/build_site.py`, which builds every version of the manual in every language:

| Address                  | Built from                                                         |
| ------------------------ | ------------------------------------------------------------------ |
| `/en/latest/`            | `master`, which is the version in `manual/conf.py`.                |
| `/en/0.5/`               | The newest `v0.5.*` tag and likewise for each older version.      |
| `/<language>/<version>/` | The same, for each language that has a translation in `locale/`.   |

The root of the site opens the start page in the reader's language.  Every page has menus to switch the version and the language and the pages of older versions have a banner that links to the current version.  `404.html` sends addresses from before the manual had versions, such as `/rigging/index.html`, to the newest version that has the page.  It also sends an address that names the latest version by its number, such as `/en/0.6/`, to `/en/latest/`.  Only the English build of `master` treats warnings as errors, like `make check`.

To preview the site, run `make site` and then `make serve-site`.  It serves the site on http://127.0.0.1:8000 the way GitHub Pages does, so the redirects work.  If `make livehtml` already uses that port, run `make serve-site PORT=8001`.

### Releases

1. Before the next release is merged into `master`, tag the outgoing version if `master` has changed since its last tag.  For a revision of the manual alone, add a number after the version: `v0.6.0-1`.
2. Merge the release, which raises the version in `manual/conf.py` and tag the merge, for example `v0.7.0`.  `master` is now `/en/latest/` and the tag from step 1 is `/en/0.6/`.
3. To fix an older version, branch from its tag, commit the fix, tag it (`v0.5.0-1`), and push the tag.  Pushing a tag does not deploy, so run the workflow on `master` afterwards.

Each version takes about 25 MB for each language, and GitHub Pages allows 1 GB.  To drop old versions from the site, raise `OLDEST_VERSION` in `publish/build_site.py`.

## Layout

| Path                          | Contents                                                                                       |
| ----------------------------- | ---------------------------------------------------------------------------------------------- |
| `manual/`                     | The Sphinx source: `conf.py`, `index.rst`, and one folder per chapter.                         |
| `manual/_static/`             | Static files for the HTML output (CSS, logo).                                                  |
| `locale/`                     | Translation catalogs: `locale/<language>/LC_MESSAGES/*.po`.                                    |
| `publish/`                    | The published site: `build_site.py`, the menus, the redirects, and `serve.py` to preview it.   |
| `requirements.txt`            | Python dependencies.  The Pages workflow installs this file.                     |
| `requirements-dev.txt`        | The above, plus `sphinx-autobuild` and `sphinx-intl`.                                          |
| `.github/workflows/pages.yml` | The GitHub Pages build and deployment.  See Publishing.                                        |
| `.editorconfig`               | Editor settings: reStructuredText is indented with tabs.                                       |

Pages are written in reStructuredText.  MyST Markdown (`.md`) is also enabled.  Each chapter is a folder holding an `index.rst` with its table of contents.  A page that is not written yet holds a `.. todo::` that says what it will cover, and the empty headings it will be written under.  The heading, indentation, Reference block, and See also conventions are in the manual's Writing Guide (`manual/about/contribute/writing_guide.rst`).

The version in `manual/conf.py` is written by hand: keep it in step with `VERSION` in Umamo's `ProjectInfo.kt`.

## Translations

Translations use gettext through `sphinx-intl`.

```bash
make gettext                  # Extracts the translatable strings into build/gettext
make update-po LANG_CODE=fr   # Creates or updates locale/fr/LC_MESSAGES/*.po
make html O="-D language=fr"  # Builds the French manual
```

Only the `.po` files are committed.  The `.pot` templates and compiled `.mo` files are generated and ignored.

A language is published at `/<language>/latest/` and added to the language menu once its `.po` files have at least one translated string.  Each version uses the `.po` files of its own tag.

## License

GPLv3.  See [LICENSE](LICENSE).
