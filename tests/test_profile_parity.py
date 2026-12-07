"""Parity and redirect-shell contract tests for assistassets-ai/.github."""

import os
import re
from datetime import date, timedelta
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent

SOURCE_PATHS = {
    "root_readme": REPO_ROOT / "README.md",
    "profile_readme_en": REPO_ROOT / "profile" / "README.md",
    "profile_readme_de": REPO_ROOT / "profile" / "README_de.md",
    "llms": REPO_ROOT / "llms.txt",
    "changelog": REPO_ROOT / "CHANGELOG.md",
    "security": REPO_ROOT / "SECURITY.md",
    "code_of_conduct": REPO_ROOT / "CODE_OF_CONDUCT.md",
    "contributing": REPO_ROOT / "CONTRIBUTING.md",
}
PARITY_DATE_SOURCES = ("root_readme", "profile_readme_en", "profile_readme_de", "llms", "changelog")
MOVED_REPOS = ("FinancialProof",)
PRIVATE_REPOS_ENV = "ASSISTASSETS_PRIVATE_REPOS"
ISO_DATE = r"\d{4}-\d{2}-\d{2}"
LAST_CHECK_PATTERNS = {
    "root_readme": rf"<!-- public-index-last-checked:\s*({ISO_DATE})\s*-->",
    "profile_readme_en": rf"<!-- last-checked:\s*({ISO_DATE})\s*-->",
    "profile_readme_de": rf"<!-- last-checked:\s*({ISO_DATE})\s*-->",
    "llms": rf"^## Last-checked:\s*({ISO_DATE})\s*$",
    "changelog": rf"<!-- last-checked:\s*({ISO_DATE})\s*-->",
}


def latest_changelog_section(text: str) -> str:
    """Return only the newest version section, excluding historical snapshots."""
    headings = list(re.finditer(rf"^## \[[^]]+\] - {ISO_DATE}\s*$", text, re.MULTILINE))
    assert headings, "No versioned changelog section found"
    end = headings[1].start() if len(headings) > 1 else len(text)
    return text[headings[0].start() : end]


def current_text(source_id: str, text: str) -> str:
    """Limit snapshot-like parsing to the current declaration."""
    return latest_changelog_section(text) if source_id == "changelog" else text


def extract_last_checked(source_id: str, text: str) -> str:
    matches = re.findall(
        LAST_CHECK_PATTERNS[source_id],
        current_text(source_id, text),
        flags=re.MULTILINE,
    )
    assert len(matches) == 1, f"Expected one last-checked marker in {source_id}, found {matches}"
    return matches[0]


def assert_last_checked_parity(contents: dict[str, str]) -> None:
    declared_dates = {
        source_id: extract_last_checked(source_id, contents[source_id])
        for source_id in PARITY_DATE_SOURCES
    }
    assert len(set(declared_dates.values())) == 1, f"Last-checked mismatch: {declared_dates}"


@pytest.fixture(scope="module")
def file_contents():
    contents = {}
    for source_id, path in SOURCE_PATHS.items():
        assert path.is_file(), f"Required file missing: {path}"
        text = path.read_bytes().decode("utf-8")
        assert "\ufffd" not in text, f"Invalid UTF-8 character in {path}"
        contents[source_id] = text
    return contents


def test_markdown_fence_balance(file_contents):
    """Verify that all markdown and text files have balanced triple backticks."""
    for filename, text in file_contents.items():
        matches = re.findall(r"^```", text, flags=re.MULTILINE)
        assert len(matches) % 2 == 0, f"Unbalanced code fences in {filename}: {len(matches)} count"


def test_check_timestamp_parity(file_contents):
    """Compare the last-checked values declared by all parity sources."""
    assert_last_checked_parity(file_contents)


@pytest.mark.parametrize("source_id", PARITY_DATE_SOURCES)
def test_check_timestamp_regression_isolated_per_source(file_contents, source_id):
    """Prove that an isolated marker drift is detected in every source."""
    current = extract_last_checked(source_id, file_contents[source_id])
    replacement = (date.fromisoformat(current) + timedelta(days=1)).isoformat()
    mutated_text, replacements = re.subn(
        LAST_CHECK_PATTERNS[source_id],
        lambda match: match.group(0).replace(match.group(1), replacement),
        file_contents[source_id],
        count=1,
        flags=re.MULTILINE,
    )
    assert replacements == 1
    mutated_contents = {**file_contents, source_id: mutated_text}
    with pytest.raises(AssertionError, match="Last-checked mismatch"):
        assert_last_checked_parity(mutated_contents)


@pytest.mark.parametrize("source_id", ("root_readme", "profile_readme_en", "profile_readme_de", "llms"))
def test_redirect_links_to_13upto200_and_open201miles(file_contents, source_id):
    """Verify canonical redirect links to 13upto200, companion open201miles, and moved tools."""
    text = file_contents[source_id]
    assert "https://github.com/13upto200" in text
    assert "https://github.com/open201miles" in text
    for repo in MOVED_REPOS:
        assert f"https://github.com/13upto200/{repo}" in text
        assert f"https://github.com/assistassets-ai/{repo}" not in text


def test_only_dot_github_referenced_in_assistassets_ai(file_contents):
    """Ensure only .github is referenced under assistassets-ai URLs in current public files."""
    for source_id in ("root_readme", "profile_readme_en", "profile_readme_de", "llms", "security"):
        text = file_contents[source_id]
        for match in re.finditer(r"https://github\.com/assistassets-ai/([A-Za-z0-9_.-]+)", text):
            assert match.group(1) == ".github", f"Non-.github assistassets-ai repo link in {source_id}: {match.group(0)}"


def test_private_repo_leak_guard(file_contents):
    """Verify optional external private-repo denylist has zero hits in public files."""
    private_repos = [name.strip() for name in os.getenv(PRIVATE_REPOS_ENV, "").split(",") if name.strip()]
    if not private_repos:
        return
    for source_id, text in file_contents.items():
        for priv in private_repos:
            pattern = re.compile(rf"(?<![\w.-]){re.escape(priv)}(?![\w-])", re.IGNORECASE)
            assert not pattern.search(text), f"Private repository leaked into {source_id}"


def test_zero_active_domain_repos_stated(file_contents):
    assert "0 active domain repositories" in file_contents["root_readme"]
    assert "0` active domain repositories" in file_contents["profile_readme_en"]
    assert "0 aktive Fach-Repositories" in file_contents["profile_readme_en"]
    assert "0` aktive Fach-Repositories" in file_contents["profile_readme_de"]
    assert "Active domain repository count in assistassets-ai: 0" in file_contents["llms"]


def test_profile_language_cross_links(file_contents):
    assert 'href="README_de.md"' in file_contents["profile_readme_en"]
    assert 'href="README.md"' in file_contents["profile_readme_de"]


def test_no_advice_boundary_stated(file_contents):
    assert "No-Advice Boundary" in file_contents["profile_readme_en"]
    assert "Keine Finanzberatung" in file_contents["profile_readme_en"]
    assert "Keine Finanzberatung" in file_contents["profile_readme_de"]
    assert "not a financial adviser" in file_contents["llms"]


def test_no_ellmos_brand_in_public_surfaces(file_contents):
    for source_id in ("root_readme", "profile_readme_en", "profile_readme_de", "llms", "security"):
        assert "ellmos" not in file_contents[source_id].lower()


def test_umlauts_in_german_sections(file_contents):
    for source_id in ("profile_readme_en", "profile_readme_de"):
        text = file_contents[source_id]
        assert "Hülle" in text
        assert "öffentlich" in text
    assert "ausschließlich" in file_contents["profile_readme_de"]


def test_security_policy_invariants(file_contents):
    sec_content = file_contents["security"]
    assert "48 hours" in sec_content or "48h" in sec_content
    assert "Zero-Egress" in sec_content
    assert "Unprivileged User Mode" in sec_content
    assert "Data Integrity" in sec_content
    assert "No-Advice Boundary" in sec_content


def test_banner_assets_integrity():
    """Verify official profile banner and asset files exist and are non-empty."""
    for asset_rel in ("profile/banner.png", "profile/banner.svg", "profile/logo.jpg"):
        asset_path = REPO_ROOT / asset_rel
        assert asset_path.is_file(), f"Missing profile asset: {asset_rel}"
        assert asset_path.stat().st_size > 1000, f"Asset file too small: {asset_rel}"
