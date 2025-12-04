# GitHub repository settings configuration
# This is a reference file for your GitHub repository settings

## Branch Protection Rules (set in GitHub UI):
## Main branch should have:
# - Require pull request reviews before merging (at least 1)
# - Require status checks to pass before merging (tests, code-quality)
# - Require branches to be up to date before merging
# - Include administrators in restrictions

## Secrets to add in GitHub Settings > Secrets:
# - PYPI_API_TOKEN: Your PyPI API token (for publishing packages)
# - CODECOV_TOKEN: Your Codecov token (optional, for coverage reports)

## Recommended settings:
# - Auto-delete head branches (enabled)
# - Allow auto-merge (enabled)
# - Dismiss stale pull request approvals (enabled)
# - Require code review from code owners (if .github/CODEOWNERS exists)

## Labels to create:
# - bug (red #d73a4a)
# - enhancement (blue #a2eeef)
# - documentation (purple #0075ca)
# - good first issue (green #7057ff)
# - help wanted (orange #008672)

## Milestone suggestions:
# - Version 0.1.0 (Alpha)
# - Version 0.2.0
# - Version 1.0.0
