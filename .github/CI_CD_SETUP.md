# GitHub Actions CI/CD Setup Guide

Your AgentTrainer project now has a complete CI/CD pipeline set up!

## What's Been Created

### 1. **GitHub Workflows** (`.github/workflows/`)
   - **tests.yml**: Runs tests on Python 3.11 & 3.12, multiple OS (Ubuntu, Windows, macOS)
   - **code-quality.yml**: Runs flake8, black, pylint, and mypy checks
   - **build-deploy.yml**: Builds distribution and publishes to PyPI (on version tags)
   - **docs.yml**: Placeholder for documentation generation

### 2. **Configuration Files**
   - **pyproject.toml**: Modern Python project configuration with Black, Pylint, MyPy settings
   - **CONTRIBUTING.md**: Guidelines for contributors
   - **GITHUB_SETTINGS.md**: Reference for GitHub repository settings
   - **.gitignore**: Excludes common Python build artifacts

### 3. **Project Files** (Updated)
   - **requirements-dev.txt**: Development dependencies
   - **setup.py**: Package configuration
   - **README.md**: Project documentation
   - **LICENSE**: MIT License

## Next Steps to Activate CI/CD

### 1. Create GitHub Repository
```bash
# On GitHub, create a new repository named "AgentTrainer"
# Then in your local project:
git remote add origin https://github.com/yourusername/AgentTrainer.git
git branch -M main
git push -u origin main
```

### 2. Configure GitHub Settings
Go to your repository Settings:

**Branch Protection Rules:**
- Go to `Settings > Branches > Add rule`
- Set branch name pattern: `main`
- Enable:
  - ✅ Require a pull request before merging
  - ✅ Require status checks to pass
  - ✅ Require branches to be up to date
  - ✅ Include administrators in restrictions

**Repository Secrets:**
- Go to `Settings > Secrets and variables > Actions`
- Add `PYPI_API_TOKEN` if you want to publish packages to PyPI

### 3. Enable GitHub Actions
- Go to `Actions` tab
- Workflows should auto-detect and be ready to run

## Workflow Details

### Tests Workflow (`tests.yml`)
- **Triggers**: On push to main/develop and all PRs
- **Matrix**: Tests on Python 3.11 & 3.12 across Ubuntu, Windows, macOS
- **Steps**:
  1. Install dependencies from requirements-dev.txt
  2. Install project in editable mode
  3. Run pytest with coverage
  4. Upload coverage to Codecov (optional)

### Code Quality Workflow (`code-quality.yml`)
- **Triggers**: On push to main/develop and all PRs
- **Checks**:
  1. **Black**: Code formatting
  2. **Flake8**: Python linting
  3. **Pylint**: Extended linting
  4. **MyPy**: Type checking

### Build/Deploy Workflow (`build-deploy.yml`)
- **Triggers**: On push to main and when tags are created
- **Steps**:
  1. Build Python distribution (wheel + sdist)
  2. Check with twine
  3. Publish to PyPI (only on version tags like v0.1.0)

### Release Tags
To trigger a PyPI deployment:
```bash
git tag v0.1.0
git push origin v0.1.0
```

## Local Testing

Before pushing, test locally:

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Format code
black AgentTrainer/

# Lint
flake8 AgentTrainer/
pylint AgentTrainer/ --exit-zero
mypy AgentTrainer/ --ignore-missing-imports

# Test
pytest AgentTrainer/Tests/ -v --cov=AgentTrainer
```

## Optional Enhancements

### 1. Add Codecov
- Go to https://codecov.io
- Sign in with GitHub
- Connect your repository
- Set `CODECOV_TOKEN` secret (optional, public repos don't strictly need it)

### 2. Add Code Coverage Badge
Add this to your README.md:
```markdown
[![codecov](https://codecov.io/gh/yourusername/AgentTrainer/branch/main/graph/badge.svg)](https://codecov.io/gh/yourusername/AgentTrainer)
```

### 3. Add Workflow Status Badge
Add this to your README.md:
```markdown
[![Tests](https://github.com/yourusername/AgentTrainer/workflows/Tests/badge.svg)](https://github.com/yourusername/AgentTrainer/actions/workflows/tests.yml)
```

### 4. Create Issues & Labels
On GitHub, create these labels:
- 🐛 `bug` (red)
- ✨ `enhancement` (blue)
- 📖 `documentation` (purple)
- 👶 `good first issue` (green)
- 🆘 `help wanted` (orange)

## File Structure After Setup

```
AgentTrainer/
├── .github/
│   ├── workflows/
│   │   ├── tests.yml
│   │   ├── code-quality.yml
│   │   ├── build-deploy.yml
│   │   └── docs.yml
│   └── GITHUB_SETTINGS.md
├── AgentTrainer/
│   ├── Agents/
│   ├── Models/
│   ├── Tests/
│   ├── Trainers/
│   └── UI/
├── .devcontainer/
├── .gitignore
├── LICENSE
├── README.md
├── CONTRIBUTING.md
├── pyproject.toml
├── setup.py
└── requirements-dev.txt
```

## Troubleshooting

### Workflows not running?
- Check that workflows are enabled in `Settings > Actions > General`
- Ensure you've pushed to main/develop branches
- Check the `Actions` tab for error logs

### Tests failing?
- Run locally first: `pytest AgentTrainer/Tests/ -v`
- Check Python version compatibility (3.11+)
- Verify all dependencies install correctly

### PyPI publish failing?
- Ensure `PYPI_API_TOKEN` is set correctly
- Verify token has upload permissions
- Check version isn't already published (change version in setup.py)

## Questions?

Refer to:
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [PyPI Documentation](https://packaging.python.org/)
- [Black Documentation](https://black.readthedocs.io/)
