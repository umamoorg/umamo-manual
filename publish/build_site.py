#!/usr/bin/env python3
"""Build the published manual: every version, in every language, as one site.

The site is laid out as /<language>/<version>/, for example /en/latest/ and
/en/0.5/.  The working tree is built as "latest".  Each older minor version X.Y
is built from its newest vX.Y* tag, so a tag is all it takes to keep a version
online.  A language is published for a version once that version's locale/
folder has at least one translated string.

After the builds, every page gets the version and language menus, and the
root of the site gets index.html (which picks a language), one index.html for
each language, and 404.html (which sends addresses from before the manual had
versions to the right page).

Run it with `make site`, and preview the result with `make serve-site`.  It
needs a full clone of the repository: a shallow clone has no tags, and the
older versions would be missing from the site.
"""

from __future__ import annotations

import ast
import html
import json
import posixpath
import re
import shutil
import subprocess
import sys
import tarfile
from dataclasses import dataclass, field
from pathlib import Path
from string import Template
from typing import NoReturn
from urllib.parse import urlsplit

from babel import Locale, UnknownLocaleError
from babel.messages.pofile import read_po
from packaging.version import InvalidVersion, Version

# Where the site is served.  Canonical links and the 404 page are made from it.
SITE_URL = "https://docs.umamo.org/"

# The oldest minor version to publish.  Raise it to take old versions off the
# site, for example when the site grows close to the GitHub Pages limit of 1 GB.
OLDEST_VERSION = "0.5"

ROOT = Path(__file__).resolve().parent.parent
PUBLISH_DIR = ROOT / "publish"
OUT_DIR = ROOT / "build" / "site"
WORK_DIR = ROOT / "build" / "site-work"

LATEST = "latest"
# Version folders that were renamed, and their new names.  404.html sends an
# address in an old folder to the same page in the new one.  /stable/ was live
# for a day before it was renamed to /latest/.
RENAMED_VERSIONS = {"stable": LATEST}
ASSETS = "_umamo"
BANNER_TOKEN = "@@UMAMO_LATEST@@"
SEARCH_FORM = '<form class="sidebar-search-container"'
CANONICAL = re.compile(r'<link rel="canonical" href="([^"]*)"\s*/?>')


@dataclass(frozen=True)
class Language:
    code: str  # Sphinx's code, the folder name in locale/: "pt_BR"
    slug: str  # the folder in the site's URLs: "pt-br"
    name: str  # the language's own name: "Português (Brasil)"


@dataclass
class ManualVersion:
    slug: str  # the folder in the site's URLs: "latest" or "0.5"
    number: str  # "0.6"
    ref: str | None  # the tag it is built from, or None for the working tree
    source: Path  # the folder that holds manual/ and locale/
    languages: list[Language]
    pages: set[str] = field(default_factory=set)

    @property
    def is_latest(self) -> bool:
        return self.ref is None

    @property
    def label(self) -> str:
        return f"{self.number} (latest)" if self.is_latest else self.number

    def speaks(self, slug: str) -> bool:
        return any(language.slug == slug for language in self.languages)


def info(message: str) -> None:
    print(f"build_site: {message}", flush=True)


def warn(message: str) -> None:
    print(f"build_site: warning: {message}", file=sys.stderr, flush=True)


def fail(message: str) -> NoReturn:
    print(f"build_site: error: {message}", file=sys.stderr, flush=True)
    sys.exit(1)


def git(*args: str) -> str:
    result = subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, text=True, check=False
    )
    if result.returncode != 0:
        fail(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout


def git_succeeds(*args: str) -> bool:
    result = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, check=False)
    return result.returncode == 0


# -- Versions -----------------------------------------------------------------


def minor_of(version: Version) -> tuple[int, int]:
    release = version.release + (0,)
    return release[0], release[1]


def format_minor(minor: tuple[int, int]) -> str:
    return f"{minor[0]}.{minor[1]}"


def conf_version(source: str) -> str | None:
    """Return the `version = "X.Y"` value of a conf.py, without running it."""
    for node in ast.parse(source).body:
        if (
            isinstance(node, ast.Assign)
            and isinstance(node.value, ast.Constant)
            and isinstance(node.value.value, str)
            and any(isinstance(t, ast.Name) and t.id == "version" for t in node.targets)
        ):
            return node.value.value
    return None


def parse_minor(number: str | None) -> tuple[int, int] | None:
    try:
        return minor_of(Version(number)) if number else None
    except InvalidVersion:
        return None


def check_full_clone() -> None:
    if not git_succeeds("rev-parse", "--is-inside-work-tree"):
        fail("this is not a git clone, so the older versions cannot be built.")
    if git("rev-parse", "--is-shallow-repository").strip() == "true":
        fail(
            "this is a shallow clone, so the tags of the older versions are "
            "missing.  Run `git fetch --unshallow --tags`, or check out with "
            "`fetch-depth: 0` in GitHub Actions."
        )


def latest_minor() -> tuple[int, int]:
    conf = (ROOT / "manual" / "conf.py").read_text(encoding="utf-8")
    minor = parse_minor(conf_version(conf))
    if minor is None:
        fail('manual/conf.py needs a line such as `version = "0.6"`.')
    return minor


def find_old_versions(latest: tuple[int, int]) -> list[tuple[tuple[int, int], str]]:
    """Return (minor, tag) for each older minor version, newest first.

    Each minor version is built from its newest tag, by version and then by
    date, so v0.6.0-1 (a revision of the manual for 0.6.0) wins over v0.6.0.
    """
    oldest = minor_of(Version(OLDEST_VERSION))
    newest: dict[tuple[int, int], tuple[Version, int, str]] = {}
    listing = git(
        "for-each-ref", "--format=%(refname)%09%(creatordate:unix)", "refs/tags/v*"
    )
    for line in listing.splitlines():
        refname, _, date = line.partition("\t")
        tag = refname.removeprefix("refs/tags/")
        try:
            version = Version(tag)
        except InvalidVersion:
            continue
        if version.is_prerelease:
            continue
        minor = minor_of(version)
        if minor == latest or minor < oldest:
            continue
        if minor > latest:
            warn(
                f"skipping {tag}: it is newer than the working tree, which is "
                f"version {format_minor(latest)} in manual/conf.py."
            )
            continue
        if not git_succeeds("cat-file", "-e", f"{tag}:manual/conf.py"):
            warn(f"skipping {tag}: it has no manual/conf.py.")
            continue
        candidate = (version, int(date or 0), tag)
        if minor not in newest or candidate[:2] > newest[minor][:2]:
            newest[minor] = candidate

    found = []
    for minor in sorted(newest, reverse=True):
        tag = newest[minor][2]
        tagged = parse_minor(conf_version(git("show", f"{tag}:manual/conf.py")))
        if tagged != minor:
            warn(f"{tag} builds as {format_minor(minor)}, but its manual/conf.py disagrees.")
        found.append((minor, tag))
    return found


def extract(tag: str) -> Path:
    """Write the files of a tag to the work folder, the way git archive has them."""
    target = WORK_DIR / "src" / tag
    target.mkdir(parents=True)
    with subprocess.Popen(
        ["git", "archive", "--format=tar", tag], cwd=ROOT, stdout=subprocess.PIPE
    ) as process:
        with tarfile.open(fileobj=process.stdout, mode="r|") as archive:
            archive.extractall(target, filter="data")
    if process.returncode != 0:
        fail(f"git archive {tag} failed.")
    return target


# -- Languages ----------------------------------------------------------------


def make_language(code: str) -> Language:
    try:
        locale = Locale.parse(code)
        name = locale.get_display_name(locale) or code
    except (ValueError, UnknownLocaleError):
        name = code
    return Language(
        code=code, slug=code.lower().replace("_", "-"), name=name[:1].upper() + name[1:]
    )


ENGLISH = make_language("en")


def has_translation(path: Path) -> bool:
    try:
        with path.open("rb") as file:
            catalog = read_po(file)
    except Exception as error:
        fail(f"cannot read {path}: {error}")
    for message in catalog:
        if not message.id or message.fuzzy:
            continue
        strings = message.string if isinstance(message.string, (list, tuple)) else [message.string]
        if any(strings):
            return True
    return False


def find_languages(source: Path) -> list[Language]:
    """English, and each language in locale/ with at least one translated string."""
    languages = [ENGLISH]
    locale_dir = source / "locale"
    if not locale_dir.is_dir():
        return languages
    for folder in sorted(path for path in locale_dir.iterdir() if path.is_dir()):
        if folder.name.lower() == "en":
            continue
        catalogs = sorted((folder / "LC_MESSAGES").rglob("*.po"))
        if any(has_translation(catalog) for catalog in catalogs):
            languages.append(make_language(folder.name))
    return languages


# -- Building -----------------------------------------------------------------


def banner(version: ManualVersion, latest: ManualVersion) -> str:
    return (
        f"This manual is for Umamo {version.number}, an older version.  "
        f'<a href="{BANNER_TOKEN}">See the manual for Umamo {latest.number}</a>.'
    )


def build(version: ManualVersion, language: Language, latest: ManualVersion) -> None:
    out = OUT_DIR / language.slug / version.slug
    doctrees = WORK_DIR / "doctrees" / language.slug / version.slug
    command = [
        sys.executable, "-m", "sphinx", "-b", "html", "-q",
        "-d", str(doctrees),
        "-D", f"language={language.code}",
        "-D", f"html_baseurl={SITE_URL}{language.slug}/{version.slug}/",
    ]
    if not version.is_latest:
        command += [
            "-D", f"html_theme_options.source_branch={version.ref}",
            "-D", f"html_theme_options.announcement={banner(version, latest)}",
        ]
    if version.is_latest and language == ENGLISH:
        # The same strict build as `make check`: a warning stops the deploy.
        command += ["-W", "--keep-going", "-n"]
    command += [str(version.source / "manual"), str(out)]

    origin = "the working tree" if version.is_latest else version.ref
    info(f"building {language.slug}/{version.slug}/ from {origin}")
    if subprocess.run(command, cwd=ROOT, check=False).returncode != 0:
        fail(f"the build of {language.slug}/{version.slug}/ failed.")


def collect_pages(folder: Path) -> set[str]:
    pages = set()
    for path in folder.rglob("*.html"):
        page = path.relative_to(folder).as_posix()
        if not page.startswith("_"):
            pages.add(page)
    return pages


# -- Pages --------------------------------------------------------------------


def relative(here: str, target: str) -> str:
    """The link from the page at site path `here` to the site path `target`."""
    return posixpath.relpath(target, posixpath.dirname(here) or ".")


def address(version: ManualVersion, language: Language, page: str) -> str:
    """The site path of `page` in `version`, or the nearest page it has.

    That is the same page if the version has it, or else its start page, in the
    same language if the version has it, or else in English.
    """
    slug = language.slug if version.speaks(language.slug) else ENGLISH.slug
    return f"{slug}/{version.slug}/{page if page in version.pages else 'index.html'}"


def option(value: str, label: str, selected: bool, same_page: bool, lang: str = "") -> str:
    attributes = f' value="{html.escape(value)}"'
    if selected:
        attributes += " selected"
    if same_page:
        attributes += " data-same-page"
    if lang:
        attributes += f' data-lang="{lang}"'
    return f"<option{attributes}>{html.escape(label)}</option>"


def menu(kind: str, label: str, options: list[str]) -> str:
    return (
        f'<label class="umamo-switch-item"><span class="umamo-switch-label">{label}</span>'
        f'<select data-umamo-switch="{kind}" autocomplete="off">{"".join(options)}</select></label>'
    )


def menus(
    here: str, page: str, version: ManualVersion, language: Language, versions: list[ManualVersion]
) -> str:
    version_options = [
        option(
            relative(here, address(other, language, page)),
            other.label,
            selected=other is version,
            same_page=page in other.pages,
        )
        for other in versions
    ]
    parts = [menu("version", "Version", version_options)]
    if len(version.languages) > 1:
        language_options = [
            option(
                relative(here, f"{other.slug}/{version.slug}/{page}"),
                other.name,
                selected=other == language,
                same_page=True,
                lang=other.slug,
            )
            for other in version.languages
        ]
        parts.append(menu("language", "Language", language_options))
    return f'<div class="umamo-switch">{"".join(parts)}</div>'


def replace_once(text: str, old: str, new: str, path: Path) -> str:
    count = text.count(old)
    if count != 1:
        fail(f"{path} should have {old!r} once, but has it {count} times.")
    return text.replace(old, new)


def postprocess(
    version: ManualVersion, language: Language, versions: list[ManualVersion], latest: ManualVersion
) -> None:
    folder = OUT_DIR / language.slug / version.slug
    (folder / ".buildinfo").unlink(missing_ok=True)
    hide_edit_link = not version.is_latest or language != ENGLISH

    for path in sorted(folder.rglob("*.html")):
        page = path.relative_to(folder).as_posix()
        if page.startswith("_"):
            continue
        here = f"{language.slug}/{version.slug}/{page}"
        text = path.read_text(encoding="utf-8")

        head = (
            f'<link rel="stylesheet" href="{relative(here, f"{ASSETS}/site.css")}">'
            f'<script defer src="{relative(here, f"{ASSETS}/site.js")}"></script>'
        )
        if hide_edit_link:
            # Editing on a tag fails on GitHub, and a translation is not edited
            # in the English source.
            head += "<style>.edit-this-page{display:none}</style>"
        text = replace_once(text, "</head>", head + "</head>", path)
        text = replace_once(
            text, SEARCH_FORM, menus(here, page, version, language, versions) + SEARCH_FORM, path
        )
        if not version.is_latest:
            latest_link = relative(here, address(latest, language, page))
            text = replace_once(text, BANNER_TOKEN, html.escape(latest_link), path)

        # Sphinx links each page to its own address.  A page that is also in
        # the latest version, in the same language, points search engines
        # there instead.
        found = CANONICAL.findall(text)
        if found != [SITE_URL + here]:
            fail(f"{path} has the canonical link(s) {found}, not {SITE_URL + here}.")
        canonical = SITE_URL + here
        if not version.is_latest and page in latest.pages and latest.speaks(language.slug):
            canonical = f"{SITE_URL}{language.slug}/{LATEST}/{page}"
        text = CANONICAL.sub(f'<link rel="canonical" href="{canonical}">', text, count=1)

        path.write_text(text, encoding="utf-8")


# -- Entry pages --------------------------------------------------------------


def script_json(value: object) -> str:
    """JSON that is safe inside a <script> element."""
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def language_home(versions: list[ManualVersion], slug: str) -> str:
    """The version folder that a language's start page leads to."""
    return next(version.slug for version in versions if version.speaks(slug))


def write_entry_pages(versions: list[ManualVersion], latest: ManualVersion) -> None:
    base = urlsplit(SITE_URL).path or "/"
    slugs = list(dict.fromkeys(lang.slug for version in versions for lang in version.languages))
    languages = {lang.slug: lang for version in versions for lang in version.languages}

    index = Template((PUBLISH_DIR / "index.html").read_text(encoding="utf-8"))
    targets = {slug: f"{slug}/{language_home(versions, slug)}/" for slug in slugs}
    (OUT_DIR / "index.html").write_text(
        index.substitute(
            canonical=f"{SITE_URL}{ENGLISH.slug}/{LATEST}/",
            fallback=targets[ENGLISH.slug],
            targets=script_json(targets),
        ),
        encoding="utf-8",
    )

    redirect = Template((PUBLISH_DIR / "redirect.html").read_text(encoding="utf-8"))
    for slug in slugs:
        home = language_home(versions, slug)
        (OUT_DIR / slug / "index.html").write_text(
            redirect.substitute(
                lang=languages[slug].code.replace("_", "-"),
                canonical=f"{SITE_URL}{slug}/{home}/",
                target=f"{home}/",
            ),
            encoding="utf-8",
        )

    site = {
        "base": base,
        "latestNumber": latest.number,
        "renamed": RENAMED_VERSIONS,
        "languages": slugs,
        "versions": [
            {
                "slug": version.slug,
                "languages": [lang.slug for lang in version.languages],
                "pages": sorted(version.pages),
            }
            for version in versions
        ],
    }
    not_found = Template((PUBLISH_DIR / "404.html").read_text(encoding="utf-8"))
    (OUT_DIR / "404.html").write_text(
        not_found.substitute(site=script_json(site), home=f"{base}{ENGLISH.slug}/{LATEST}/"),
        encoding="utf-8",
    )


def copy_assets() -> None:
    assets = OUT_DIR / ASSETS
    assets.mkdir(parents=True)
    for name in ("site.css", "site.js"):
        shutil.copyfile(PUBLISH_DIR / name, assets / name)


def summary(versions: list[ManualVersion]) -> None:
    for version in versions:
        if version.is_latest:
            commit = git("rev-parse", "--short", "HEAD").strip()
            origin = f"the working tree at {commit}"
            if git("status", "--porcelain").strip():
                origin += ", with local changes"
        else:
            commit = git("rev-parse", "--short", f"{version.ref}^{{commit}}").strip()
            origin = f"{version.ref} at {commit}"
        languages = ", ".join(lang.slug for lang in version.languages)
        info(f"{version.label}: {origin}; languages: {languages}")
    size = sum(path.stat().st_size for path in OUT_DIR.rglob("*") if path.is_file())
    info(f"site written to {OUT_DIR.relative_to(ROOT)}, {size / 1_000_000:.0f} MB")


def main() -> None:
    check_full_clone()
    latest_number = latest_minor()
    for folder in (OUT_DIR, WORK_DIR):
        shutil.rmtree(folder, ignore_errors=True)

    versions = [
        ManualVersion(
            slug=LATEST,
            number=format_minor(latest_number),
            ref=None,
            source=ROOT,
            languages=find_languages(ROOT),
        )
    ]
    for minor, tag in find_old_versions(latest_number):
        source = extract(tag)
        versions.append(
            ManualVersion(
                slug=format_minor(minor),
                number=format_minor(minor),
                ref=tag,
                source=source,
                languages=find_languages(source),
            )
        )
    latest = versions[0]

    for version in versions:
        for language in version.languages:
            build(version, language, latest)
    for version in versions:
        version.pages = collect_pages(OUT_DIR / ENGLISH.slug / version.slug)
    for version in versions:
        for language in version.languages:
            postprocess(version, language, versions, latest)
    write_entry_pages(versions, latest)
    copy_assets()
    summary(versions)


if __name__ == "__main__":
    main()