@_:
    just --list --unsorted

[group("lifecycle")]
clean:
    rm -rf \
        .artifacts \
        .cache \
        megalinter-reports \
        .venv
    find . -type f -name ".DS_Store" -delete

[group("lifecycle")]
install *args:
    uv sync --all-groups {{ args }}

[group("lifecycle")]
upgrade:
    just install --upgrade

[group("lifecycle")]
fresh: clean install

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
