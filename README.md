# pythonings

[Rustlings](https://github.com/rust-lang/rustlings) and
[Ziglings](https://codeberg.org/ziglings/exercises/) style exercises for advanced
Python: small broken programs that you fix, one at a time, while the checks run
as you save.

**Documentation:** <https://muratcanozdemir.github.io/pythonings/>

## Start

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then:

```bash
git clone https://github.com/muratcanozdemir/pythonings.git
cd pythonings
uv run pythonings
```

uv fetches Python 3.14 if you do not have it. In watch mode, type `h` for a hint,
`n` for the next exercise and `q` to quit, each followed by Enter.

| Command | What it does |
|---|---|
| `uv run pythonings` | watch the current exercise |
| `uv run pythonings list` | show progress |
| `uv run pythonings run <name>` | check one exercise |
| `uv run pythonings hint <name>` | get a hint |
| `uv run pythonings solution <name>` | compare, once yours passes |
| `uv run pythonings reset <name>` | start an exercise over |

## What is inside

68 exercises: iterators, collections, context managers, functools, pathlib,
comprehensions, generators, decorators, classic gotchas, the data model,
dependency injection, dataclasses, pattern matching, typing, exceptions,
logging, threads, asyncio, performance, Python 3.14 features and three quizzes.

## Developing

```bash
uv run pytest          # every exercise fails as shipped, every solution passes
uv run ruff check
mdbook serve docs      # the book
```

See [Contributing exercises](docs/src/contributing.md).

## License

[MIT](LICENSE)
