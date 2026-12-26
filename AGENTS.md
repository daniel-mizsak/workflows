# AGENTS.md

## GitHub Actions

- When changing a reusable workflow or action, flag any breaking changes and explain what callers need to update.
- In `.github/`, pin external actions and reusable workflows to a full commit SHA with a version comment.
  Use `$/` for references within this repository.
- Start workflows with `permissions: {}`. Grant only the permissions each job needs and explain write access in a comment.

## Documentation

- Keep input descriptions, examples and documentation in sync.
- Write complete caller workflows in `docs_src/` and include the named `example` section in the corresponding page under `docs/`.
  Use the published major version tag in examples.

## Validation

- Run `just prek` when changing files.
- Run `just build-documentation` after changing documentation, examples or Zensical settings.
- When changing the `setup-just` example or its requirements, check that `just-version` matches the `rust-just` pin.
