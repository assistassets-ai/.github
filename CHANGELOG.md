# Changelog

All notable changes to the `assistassets-ai` organization profile and shared community context will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Maintenance & Health Audit (2026-12-04)
- Re-checked the live GitHub organization inventory: `FinancialProof` and `.github` are the 2 active public repositories; no active public repository is missing from the directory.
- Refreshed the public activity snapshot with the latest observed `FinancialProof` push (2026-11-15) and `.github` push timestamp (2026-12-03 UTC; audit completed 2026-12-04 Europe/Berlin).
- Synchronized the verification date across the English and German profile pages, root README, and `llms.txt`; the existing visual layout and search vocabulary remain clear and complete.
- Updated the existing profile parity assertions to the current verification and activity dates.

### Maintenance & Health Audit (2026-11-05)
- Re-verified via live GitHub API that `FinancialProof` (`master`, latest observed push 2026-10-15) and `.github` (`main`, current profile maintenance push 2026-11-05) remain the active public repositories (2 active public repositories in total).
- Preserved zero-private-leak invariant: all 9 private and internal repositories remain strictly excluded from all public-facing profile documents and `llms.txt`.
- Synchronized verification and check timestamps across all 5 profile surfaces to **2026-11-05** (German: **05.11.2026**).
- Updated `.github` public activity snapshot to reflect **2026-11-05** (German: **05.11.2026**) while maintaining `FinancialProof` at 2026-10-15.
- Added bilateral quick-jump navigation anchors across English and German profile landing pages to improve accessibility and human readability.
- Expanded curated search phrases and discovery vocabulary in English and German profile READMEs and `llms.txt` for improved GitHub-native and external search visibility.
- Updated automated profile parity contract suites (`tests/test_profile_parity.py` and `tests/profile_parity.ps1`) to assert 2026-11-05 timestamp alignment.

### Maintenance & Health Audit (2026-10-31)
- Re-verified via live GitHub API that `FinancialProof` (`master`, latest observed push 2026-10-15) and `.github` (`main`, current profile maintenance push 2026-10-31) are the only 2 active public repositories.
- Zero-private-leak invariant preserved: All private and internal repositories remain strictly excluded from public profile documents, tables, and llms.txt.
- Updated public activity snapshot timestamps to reflect FinancialProof (2026-10-15) and .github (2026-10-31).
- Updated FinancialProof test coverage metrics to 218+ Pytest passed and 151 Web Companion passed across profile and llms.txt.
- Synchronized verification timestamp across all profile surfaces to **2026-10-31** (German: **31.10.2026**).
- Hardened private repository leak guard in test suite to prevent leaks of new private repositories.

## [1.0.12] - 2026-09-30

### Maintenance & Health Audit
- Re-verified via live GitHub API that `FinancialProof` (`master`, latest observed push 2026-09-22) and `.github` (`main`, current profile maintenance push 2026-09-30) are the only 2 active public repositories.
- Private and internal repository names and counts remain strictly omitted from public profile surfaces; the automated leak guard now covers the current private-name denylist without publishing those names in user-facing READMEs or `llms.txt`.
- Synchronized the public-index check date to **2026-09-30** (German: **30.09.2026**) across `README.md`, `profile/README.md`, `profile/README_de.md`, and `llms.txt`.
- Synchronized the `.github` activity snapshot to 2026-09-30 while keeping the FinancialProof latest public push at 2026-09-22.
- Re-ran profile parity and integrity checks after the refresh.

## [1.0.11] - 2026-09-24

### Maintenance & Health Audit
- Re-verified via live GitHub API that `FinancialProof` (`master`, latest observed push 2026-09-22) and `.github` (`main`, latest observed push 2026-09-24) are the only 2 active public repositories.
- Private and internal repository names and counts remain strictly omitted under zero-leak policy.
- Synchronized the public-index check date to **2026-09-24** (German: **24.09.2026**) across `README.md`, `profile/README.md`, `profile/README_de.md`, and `llms.txt`.
- Synchronized latest push activity snapshot to 2026-09-22 (German: 22.09.2026) for FinancialProof and 2026-09-24 (German: 24.09.2026) for .github across all surfaces.
- Updated public test coverage figures and badges to reflect FinancialProof's verified 208+ core tests (218+ Pytest passing and 151 Web Companion passing, 369+ total) and Python 3.11+ compatibility baseline.
- Verified official organization banner assets (`profile/banner.png`, `profile/banner.svg`, `profile/logo.jpg` and FinancialProof's featured `assets/banner-b.png` / `assets/banner.svg` with HTTP 200 OK).
- Expanded automated contract test suite `tests/test_profile_parity.py` to 9 tests (100% green in 0.08s) including new `test_banner_assets_integrity`, and updated PowerShell parity validation `tests/profile_parity.ps1`.

## [1.0.10] - 2026-09-16

### Maintenance & Parity
- Re-verified via live GitHub API that `FinancialProof` (`master`, latest observed push 2026-07-25) and `.github` (`main`, latest observed push 2026-09-16) are the only active public repositories.
- Private and internal repository names and counts remain intentionally omitted under zero-leak policy.
- Synchronized the public-index check date to **2026-09-16** (German: **16.09.2026**) across `README.md`, `profile/README.md`, `profile/README_de.md`, and `llms.txt`.
- Modernized `SECURITY.md` to bilingual standard with explicit 48-hour response SLA, 5-business-day triage commitment, official security contacts, and security invariants (Zero-Egress & Local-First, Unprivileged User Mode, Data Integrity, and No-Advice Boundary).
- Expanded the Ecosystem & Network tables across English and German profiles and `llms.txt` to include sister organization `um-bruch` (Applied medicine, health policy, and clinical practice tools).
- Enhanced Shields.io badge bands in English and German profile READMEs with Public Repositories (2), Security SLA (48h Response / 48h Antwort), and Verification date badges.
- Added contract test suite `tests/test_profile_parity.py` using pytest covering markdown fence balance, public repository inventory, leak guards, timestamp parity, activity snapshot integrity, and ecosystem cross-linking.
- Hardened repository hygiene with a comprehensive `.gitignore` preventing accidental commits of bytecode, caches, locks, and conflict copies.

## [1.0.9] - 2026-09-10

### Maintenance
- Re-verified on 2026-09-10 through the live GitHub API that FinancialProof (master, latest observed push 2026-07-25) and .github (main, latest observed push 2026-09-05) remain the only active public repositories; private and internal repositories remain intentionally omitted.
- Synchronized the public-index check date to **2026-09-10** (German: **10.09.2026**) across README.md, profile/README.md, profile/README_de.md, and llms.txt.
- Updated the .github public activity snapshot to reflect the latest commit push (2026-09-05 / 05.09.2026) and synchronized test assertions in 	ests/profile_parity.ps1.
- Verified community issue routing, question form, and Mermaid architectural data-flow diagram syntax (0 errors across 9 files).

### Maintenance
- Re-verified on 2026-09-05 through the public GitHub API that `.github` (`main`, latest observed public push 2026-08-25) and `FinancialProof` (`master`, latest observed public push 2026-07-25) are the only two active public repositories.
- Private and internal repository names and counts remain intentionally omitted.
- Synchronized the public-index check date across `README.md`, `profile/README.md`, `profile/README_de.md`, and `llms.txt`.
- Moved Bug Report and Feature Request to GitHub's recognized `.github/ISSUE_TEMPLATE/` path, added a Question issue form for profile/community questions, and routed FinancialProof questions to its live Q&A discussion category.
- Kept organization-wide inheritance claims bounded: repositories with their own issue-template configuration can override these defaults.

## [1.0.8] - 2026-08-25

### Maintenance
- Re-verified the live GitHub organization index: `FinancialProof` and `.github` remain the only active public repositories; private/internal repositories remain intentionally omitted.
- Synchronized `README.md`, `profile/README.md`, `profile/README_de.md`, and `llms.txt` to index timestamp **2026-08-25** (German: **25.08.2026**).
- Updated the `.github` activity snapshot and added risk-aware discovery phrases for offline-first financial evidence review and no-advice local finance assistants.

## [1.0.7] - 2026-08-14

- Replaced the privacy regression test's embedded private identifiers with public-repository URL allowlists, generic disclosure guards, and an optional externally supplied denylist, so the guard no longer republishes the data it protects.

### Added
- Integrated structured **Capability & Feature Matrix** (`## Capability & Feature Matrix` / `## Leistungs- und Feature-Matrix`) across `profile/README.md` and `profile/README_de.md`, documenting market data ingestion, technical indicators, scenario modeling, sentiment analysis, offline PWA companion, and safety boundaries.
- Added comprehensive Shields.io badge band including Public Repositories, Ecosystem (`open-bricks`), Domain (`Local-First Assistants`), Featured (`FinancialProof`), Tests Passed (`208 Passed`), Policy (`No-Advice Boundary`), and Context (`llms.txt`).

### Changed
- Re-verified the live GitHub organization index via GitHub API on **2026-08-14**: `FinancialProof` and `.github` remain the active public repositories (2 active public repositories in total); private repositories remain intentionally omitted.
- Synchronized `README.md`, `profile/README.md`, `profile/README_de.md`, and `llms.txt` to index timestamp **2026-08-14** (German: **14.08.2026**).
- Refined automated profile parity test suite `tests/profile_parity.ps1` to assert 2026-08-14 timestamps and capability matrix presence.

## [1.0.6] - 2026-08-11

### Maintenance
- Re-verified the live GitHub organization index via the GitHub API: `FinancialProof` and `.github` remain the only two active public repositories. The public check date is aligned to 2026-08-11; latest public pushes are 2026-07-25 and 2026-08-05 respectively.
- Re-verified the public FinancialProof README and banner endpoint. The repository currently documents 208 unit/regression tests (the previous 211 claim is not reproduced; the badge separately shows 204), and `assets/banner.svg` responds with HTTP 200. Public files therefore use the supported 208 figure and keep the banner target explicit.
- Reconciled the English, German, root, and machine-readable surfaces around the local-first assistant framing, FinancialProof as the first public assistant, the two-repository denominator, equivalent search phrases, and generic private-repository omission without publishing or pushing.

## [1.0.5] - 2026-08-06

### Reframing
- **Organization framing corrected:** assistassets-ai is repositioned as an organization for local-first software assistants (not a finance-only organization). FinancialProof is described as the first public assistant, not the organization's identity.
- **Added a Featured Assistant section** (`## Featured Assistant: FinancialProof`) with a banner link to FinancialProof's `assets/banner.svg`; the endpoint was rechecked as reachable (HTTP 200).
- **Added a bounded outlook sentence** noting that additional local-first assistants are in preparation, without naming private repositories or making release promises.
- **Removed private repository names from the four public navigation files:** private or internal repositories are now described generically and remain omitted from the public index.
- **Added assistant-family search phrases** alongside the existing FinancialProof-specific phrases.

## [1.0.4] - 2026-08-10

### Maintenance
- Re-verified the live GitHub organization index for `assistassets-ai` on 2026-08-10: `FinancialProof` and `.github` remain the active public repositories; private repositories remain intentionally omitted.
- Updated all landing-page index status fields to 2026-08-10 and recorded the live latest public push dates: `FinancialProof` 2026-07-25 and `.github` 2026-08-05.

## [1.0.3] - 2026-08-03

### Maintenance
- Re-verified live GitHub organization index for `assistassets-ai` on 2026-08-03: `FinancialProof` and `.github` remain the active public repositories; private repositories were explicitly kept out of public indexes.
- Updated all landing page indexes (`README.md`, `profile/README.md`, `profile/README_de.md`, `llms.txt`) to 2026-08-03, refreshing latest push dates, SEO discovery phrases, and ecosystem links.

## [1.0.2] - 2026-07-30

### Maintenance
- Re-verified the live public organization index: `FinancialProof` and `.github` remain the active public repositories; all four landing-page indexes (`README.md`, `profile/README.md`, `profile/README_de.md`, `llms.txt`) updated to 2026-07-30.

## [1.0.1] - 2026-07-29

### Maintenance
- Re-verified the live public organization index: `FinancialProof` and `.github` are the two active public repositories; all four landing-page indexes remain complete.

## [1.0.0] - 2026-07-27

### Added
- Created `profile/README_de.md` for full German i18n parity of the organization landing page.
- Added language switcher bar (`English` | `Deutsch`) to `profile/README.md` and `profile/README_de.md`.
- Added GFM `> [!NOTE]` callout for machine-readable context index and LLM navigation.
- Added Shields.io technology badges (`Python | Streamlit | SQLite`).
