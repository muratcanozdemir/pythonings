# Getting started

You need [Git](https://git-scm.com/) and [uv](https://docs.astral.sh/uv/). uv
downloads Python 3.14 for you if it is missing; neither step needs administrator
rights.

## Install uv

macOS and Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Windows:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Start

```bash
git clone https://github.com/muratcanozdemir/pythonings.git
cd pythonings
uv run pythonings
```

The runner shows the first exercise and why it fails. Open the file it names in
your editor, fix it and save. When it passes, type `n` and press Enter.

## The loop

1. Read the docstring at the top of the exercise. It states the task and links to
   the documentation.
2. Edit and save. The checks run again by themselves.
3. Stuck? Type `h` for a hint, or read the matching chapter in this book.
4. Once it passes, compare with `uv run pythonings solution <name>`.

## Keeping your work

Your answers are ordinary edits to files under `exercises/`. Commit them to a
branch of your own if you want to keep them. Progress is stored in
`.pythonings-state.json`, which Git ignores.
