# PYTHON-CI

Python CI using [uv](https://docs.astral.sh/uv/) and [just](https://just.systems/)

```yaml
permissions: {}

jobs:
  python-ci:
    permissions:
      contents: read
      id-token: write
    uses: daniel-mizsak/workflows/.github/workflows/python-ci.yml@v3
    with:
      # Directory for running the workflow
      working-directory: "."

      # Override version specified in pyproject.toml
      # Recommended to be used with GitHub releases
      package-version: ${{ github.event.release.tag_name }} # "release.tag_name" is only available for "release" events.

      # Python version to configure when installing uv
      # If uv is already installed, the workflow ignores this input and issues a warning
      python-version: "3.12"

      # Require an up-to-date uv.lock before running just install
      # Set to false to skip the workflow's uv lock --check step
      uv-locked: true

      # Whether to upload .artifacts/htmlcov to github
      # Paths are relative to working-directory
      coverage: false

      # Whether to upload .artifacts/coverage.xml to github and codecov
      # Path is relative to working-directory
      codecov: false

      # Whether to upload .artifacts/site to github
      # Path is relative to working-directory
      documentation: false

      # Whether to upload .artifacts/dist to github
      # Path is relative to working-directory
      package: false
```

If the python project should be tested against multiple python versions, use `nox` with `uv`. See [noxfile.py](https://github.com/daniel-mizsak/pyholdsport/blob/bdf2d41b67da37da21c989879a416fb6af94b88b/noxfile.py).
