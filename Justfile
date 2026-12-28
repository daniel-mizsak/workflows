@_:
    just --list --unsorted

[group("lifecycle")]
clean:
    rm -rf \
        .artifacts \
        .cache \
        .pytest_cache \
        .ruff_cache \
        megalinter-reports \
        .venv
    find . -type f -name ".DS_Store" -delete
    find . -type d -name "__pycache__" -exec rm -r {} +

[group("lifecycle")]
install *args:
    uv sync --all-groups {{ args }}

[group("lifecycle")]
upgrade:
    just install --upgrade

[group("lifecycle")]
fresh: clean install

[group("qa")]
lint:
    uv run --locked ruff check
    uv run --locked ruff format --diff

[group("qa")]
type:
    uv run --locked ty check

[group("qa")]
test *args:
    uv run --locked pytest {{ args }}

[group("qa")]
check-all: lint type test

[group("qa")]
megalinter:
    npx mega-linter-runner --flavor ci_light --env "MEGALINTER_CONFIG=.github/linters/.megalinter.yml"

[group("qa")]
prek:
    prek run --all-files

[group("documentation")]
build-documentation:
    uv run --locked --group docs zensical build --clean

[group("documentation")]
serve-documentation:
    uv run --locked --group docs zensical serve --open
