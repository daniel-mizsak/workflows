# SETUP JUST

Install rust-just using the existing uv installation, or install uv if needed.

```yaml
uses: daniel-mizsak/workflows/.github/actions/setup-just@v3
with:
  # Just version to install
  just-version: "1.43.0"

  # Python version to configure when installing uv
  python-version: "3.12"
```
