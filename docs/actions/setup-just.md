# Setup just

Install [just](https://just.systems/) from the [`rust-just`](https://pypi.org/project/rust-just/) Python package using [uv](https://docs.astral.sh/uv/).
The action installs `uv` if it is missing.

```yaml title="Step configuration" linenums="1"
--8<-- "docs_src/actions/setup-just.yml:example"
```

[:lucide-file-code: Complete example][example]{ .md-button .md-button--primary }
[:fontawesome-brands-github: Action source][source]{ .md-button }

[example]: https://github.com/daniel-mizsak/workflows/blob/main/docs_src/actions/setup-just.yml
[source]: https://github.com/daniel-mizsak/workflows/blob/main/.github/actions/setup-just/action.yml
