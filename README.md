# acme-tinycalc (internal)

A tiny calculator package for exercising CI/CD pipelines. It ships two ways:

- as a **Docker image** on GitHub's container registry (`ghcr.io`), and
- optionally as a **Python package** on a private company index (never public PyPI).

## Develop

```bash
pip install -e ".[dev]"
ruff check . && ruff format --check .
pytest
python -m build
```

## Release

1. Bump `__version__` in `src/tinycalc/__init__.py` (the only place it lives).
2. Commit, then tag and push: `git tag v0.2.0 && git push origin v0.2.0`.
3. CI tests, builds and checks that the tag matches the version, then:
   - pushes the Docker image as `:v0.2.0` and `:latest`, and
   - uploads the Python package to the private index (only if configured).

## Docker image

### What CI does

| When | What happens |
|---|---|
| Every push and PR | Builds the image and runs it (`--version`, `add 2 3`) to check it works |
| Tags `v*` | Also checks the tag matches the version, then pushes `ghcr.io/<owner>/tinycalc:<tag>` and `:latest` |

It logs in with GitHub's built-in `GITHUB_TOKEN`: **no secrets to set up.**
The workflow already asks for `packages: write`; if the push is refused, check
Settings -> Actions -> General -> Workflow permissions.

### Build and run locally

```bash
docker build -t tinycalc .
docker run --rm tinycalc add 2 3      # 5.0
docker run --rm tinycalc --version
```

### After the first push

The first push creates the package under your account (Your profile ->
Packages -> tinycalc). From its **Package settings** you can:

- **Set visibility.** Public: anyone can pull, no login, no storage limit.
  Private: only people you grant access to; storage counts against your plan.
- **Delete old versions** to stay under the free storage allowance.

### Pull and run it elsewhere

```bash
# Private images only: log in first with a personal access token (classic)
# that has the read:packages scope
echo "$GHCR_TOKEN" | docker login ghcr.io -u <your-username> --password-stdin

docker run --rm ghcr.io/<your-username>/tinycalc:v0.1.0 add 2 3
```

### Note: the base image

The Dockerfile starts `FROM python:3.12-slim`, which comes from public Docker
Hub. Companies that block Docker Hub usually mirror it in their own registry;
change the `FROM` lines to point there.

## Python package on a private index (optional)

The `publish` job is skipped until you set it up. To turn it on:

1. Add a **repository variable** `PRIVATE_INDEX_URL` (Settings -> Secrets and
   variables -> Actions -> Variables) with your index's **upload** URL.
2. Create a GitHub environment called `internal` with two secrets:

| Name | Kind | Example |
|---|---|---|
| `PRIVATE_INDEX_USERNAME` | secret | a service account or token name |
| `PRIVATE_INDEX_PASSWORD` | secret | that account's token |

Typical upload URLs (check your provider's docs):

| Provider | Upload URL shape |
|---|---|
| JFrog Artifactory | `https://<company>.jfrog.io/artifactory/api/pypi/<repo>` |
| Sonatype Nexus | `https://<host>/repository/<pypi-hosted-repo>/` |
| GitLab | `https://<host>/api/v4/projects/<project-id>/packages/pypi` |
| Azure Artifacts | `https://pkgs.dev.azure.com/<org>/<project>/_packaging/<feed>/pypi/upload/` |
| AWS CodeArtifact | from `aws codeartifact get-repository-endpoint`; username `aws`, password from `get-authorization-token` |
| pypiserver / devpi | `http://<host>:<port>/` |

## Install it (for colleagues)

```bash
pip install --index-url https://<your-index>/simple/ acme-tinycalc
```

Or set it once in `pip.conf` / the `PIP_INDEX_URL` environment variable.

**Use `--index-url`, not `--extra-index-url`.** With "extra", pip also checks
public PyPI and may pick a look-alike public package instead of yours. Point
pip only at your private index and let that index proxy public PyPI for
third-party packages (Artifactory, Nexus, CodeArtifact and Azure Artifacts all
support this).

## Use

```python
from tinycalc import add, mean

add(2, 3)  # 5
mean([1, 2, 3])  # 2.0
```

```bash
tinycalc add 2 3      # 5.0
tinycalc --version
```
