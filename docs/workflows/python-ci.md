# Python CI

Run Python checks and builds with [uv](https://docs.astral.sh/uv/) and [just](https://just.systems/).
The workflow runs `just install` and `just check-all`.
You can also build and upload documentation and package artifacts.

```yaml title="Workflow configuration" linenums="1"
--8<-- "docs_src/workflows/python-ci.yml:example"
```

[:lucide-file-code: Complete example][example]{ .md-button .md-button--primary }
[:fontawesome-brands-github: Workflow source][source]{ .md-button }

[example]: https://github.com/daniel-mizsak/workflows/blob/main/docs_src/workflows/python-ci.yml
[source]: https://github.com/daniel-mizsak/workflows/blob/main/.github/workflows/python-ci.yml

<!-- prettier-ignore-start -->
<!-- markdownlint-disable MD046 -->

??? example "Run `pytest` on multiple Python versions using `nox`"
    ```python title="noxfile.py"
    import nox

    @nox.session(python=["3.14", "3.15"], venv_backend="uv")
    def tests(session: nox.Session) -> None:
        session.run_install(
            "uv", "sync", "--locked",
            f"--python={session.virtualenv.location}",
            env={"UV_PROJECT_ENVIRONMENT": session.virtualenv.location},
        )
        session.run("pytest")
    ```

<!-- markdownlint-enable MD046 -->
<!-- prettier-ignore-end -->
