$ErrorActionPreference = 'Stop'

$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$files = @(
    (Join-Path $repoRoot 'README.md'),
    (Join-Path $repoRoot 'profile/README.md'),
    (Join-Path $repoRoot 'profile/README_de.md'),
    (Join-Path $repoRoot 'llms.txt'),
    (Join-Path $repoRoot 'CHANGELOG.md'),
    (Join-Path $repoRoot 'SECURITY.md'),
    (Join-Path $repoRoot 'tests/profile_parity.ps1')
)
$parityFiles = $files[0..3]
$communityFiles = @(
    (Join-Path $repoRoot '.github/ISSUE_TEMPLATE/bug_report.md'),
    (Join-Path $repoRoot '.github/ISSUE_TEMPLATE/feature_request.md'),
    (Join-Path $repoRoot '.github/ISSUE_TEMPLATE/question.yml'),
    (Join-Path $repoRoot '.github/ISSUE_TEMPLATE/config.yml')
)
$files += $communityFiles
$utf8Strict = [System.Text.UTF8Encoding]::new($false, $true)
$contents = @{}
$publicRepoNames = @('.github')
$publicContextNames = @('FinancialProof', '.github', 'assistassets-ai', '13upto200', 'open201miles')
$privateRepoDenylist = @(
    $env:PROFILE_PRIVATE_REPO_DENYLIST -split ';' |
        ForEach-Object { $_.Trim() } |
        Where-Object { $_ }
)

foreach ($path in $files) {
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) {
        throw "Missing parity file: $path"
    }
    $bytes = [System.IO.File]::ReadAllBytes($path)
    $contents[$path] = $utf8Strict.GetString($bytes)
    if ($contents[$path].Contains([char]0xfffd)) {
        throw "Invalid UTF-8 replacement character in $path"
    }
    $fences = ([regex]::Matches($contents[$path], '(?m)^```')).Count
    if (($fences % 2) -ne 0) {
        throw "Unbalanced Markdown fences in $path"
    }
}

$required = @(
    'FinancialProof',
    'https://github.com/13upto200',
    'https://github.com/13upto200/FinancialProof',
    'https://github.com/open201miles'
)

foreach ($entry in $contents.GetEnumerator()) {
    if ($entry.Key -in $parityFiles) {
        foreach ($needle in $required) {
            if (-not $entry.Value.Contains($needle)) {
                throw "Missing '$needle' in $($entry.Key)"
            }
        }
    }
    foreach ($pattern in @(
        'https://github\.com/assistassets-ai/([A-Za-z0-9_.-]+)',
        'https://raw\.githubusercontent\.com/assistassets-ai/([A-Za-z0-9_.-]+)',
        'https://api\.github\.com/repos/assistassets-ai/([A-Za-z0-9_.-]+)'
    )) {
        foreach ($match in [regex]::Matches(
            $entry.Value,
            $pattern,
            [System.Text.RegularExpressions.RegexOptions]::IgnoreCase
        )) {
            if ($match.Groups[1].Value -notin $publicRepoNames) {
                throw "Non-public or stale assistassets-ai repository reference in $($entry.Key): $($match.Value)"
            }
        }
    }
    foreach ($privateRepoName in $privateRepoDenylist) {
        $privatePattern = '(?i)(?<![A-Za-z0-9_-])' + [regex]::Escape($privateRepoName) + '(?![A-Za-z0-9_-])'
        if ([regex]::IsMatch($entry.Value, $privatePattern)) {
            throw "Externally denied private repository reference in $($entry.Key)"
        }
    }
}

$root = $contents[$files[0]]
$english = $contents[$files[1]]
$german = $contents[$files[2]]
$llms = $contents[$files[3]]

if (-not $root.Contains('2026-12-07')) { throw 'Root check date is not 2026-12-07' }
if (-not $english.Contains('2026-12-07')) { throw 'English profile check date is not 2026-12-07' }
if (-not $german.Contains('2026-12-07')) { throw 'German profile check date is not 2026-12-07' }
if (-not $llms.Contains('Last-checked: 2026-12-07')) { throw 'llms check date is not 2026-12-07' }

$issueConfig = $contents[$communityFiles[3]]
if (-not $issueConfig.Contains('blank_issues_enabled: false')) { throw 'Issue config must disable unstructured blank issues' }
if (-not $issueConfig.Contains('https://github.com/13upto200/FinancialProof/discussions/categories/q-a')) {
    throw 'Issue config is missing the canonical 13upto200/FinancialProof Q&A route'
}

Write-Output ('PASS redirect-shell parity: {0} files, active_domain_repos=0' -f $files.Count)
