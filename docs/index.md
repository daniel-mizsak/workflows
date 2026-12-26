# 📑 workflows

## Overview

Reusable GitHub Actions and Workflows for CI/CD.

## Getting started

<!-- prettier-ignore-start -->

!!! danger "Breaking changes"
    I use these actions and workflows in my personal projects.
    Expect major revisions and breaking changes as those projects evolve.

!!! tip "Pin actions and workflows to a full commit SHA"
    The examples use major version tags so they can follow new releases automatically.
    For example, `@v4` points to the latest release in the `v4` series.

    In your own workflows, I recommend replacing the tag with the **full commit SHA** of the release you choose.
    This keeps the code you run fixed until you update the SHA.

<!-- prettier-ignore-end -->

### Actions

| Action                              | Description                                                    |
| ----------------------------------- | -------------------------------------------------------------- |
| [Setup just](actions/setup-just.md) | Install `just` from the `rust-just` Python package using `uv`. |

### Workflows

| Workflow                                    | Description                                         |
| ------------------------------------------- | --------------------------------------------------- |
| [Python CI](workflows/python-ci.md)         | Run Python checks and builds with `uv` and `just`.  |
| [Lint CI Light](workflows/lint-ci-light.md) | Run MegaLinter with the `ci_light` flavor.          |
| [Lint Cupcake](workflows/lint-cupcake.md)   | Run MegaLinter with the `cupcake` flavor.           |
| [Prek](workflows/prek.md)                   | Run your repository's pre-commit hooks with `prek`. |
