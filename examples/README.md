# Examples

`render_variants.py` is deliberately offline: it demonstrates the domain model and exact
rendered prompts without spending tokens or requiring credentials.

Run it from the repository root:

```bash
uv run python examples/render_variants.py
```

Online comparisons belong in the CLI so configuration, output format, and failure handling stay
consistent:

```bash
uv run prompt-engineering run \
  --task "Explain why a DAG cannot contain a directed cycle." \
  --expected "cycle" \
  --expected "directed"
```
