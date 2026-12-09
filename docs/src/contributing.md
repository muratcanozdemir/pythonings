# Contributing exercises

An exercise is four things with the same `<topic>/<name>`:

| File | Content |
|---|---|
| `exercises/<topic>/<name>.py` | the broken program, with the task in its docstring |
| `solutions/<topic>/<name>.py` | a reference solution |
| `checks/<topic>/<name>.py` | pytest tests |
| an entry in `info.toml` | the order and the hint |

Also list it in the chapter under `docs/src/topics/`.

## Writing checks

Tests receive the module under test through the `ex` fixture:

```python
def test_result(ex):
    assert ex.double(2) == 4
```

The exercise **must fail** as shipped. If correct behaviour does not tell the
old code from the new, inspect the structure with `checks/helpers.py`
(`contains`, `references`, `source_of`, `mypy_errors`) or, better, observe the
behaviour that differs: count calls, feed an endless iterator, or require three
tasks to meet at a barrier. Prefer these to timing.

## Before you open a pull request

```bash
uv run pytest                 # every exercise fails, every solution passes
uv run ruff check
uv run ruff format --check
```

## Building this book

Install [mdBook](https://rust-lang.github.io/mdBook/guide/installation.html), then:

```bash
mdbook serve docs --open
```
