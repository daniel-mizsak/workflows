@_:
    just --list --unsorted

[group("lifecycle")]
clean:
    rm -rf \
        megalinter-reports
    find . -type f -name ".DS_Store" -delete

[group("qa")]
megalinter:
    npx mega-linter-runner --flavor ci_light --env "MEGALINTER_CONFIG=.github/linters/.megalinter.yml"

[group("qa")]
prek:
    prek run --all-files
