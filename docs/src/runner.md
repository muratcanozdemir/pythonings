# The runner

Every command is run from inside the repository as `uv run pythonings <command>`.

| Command | What it does |
|---|---|
| `watch` | Default. Checks the current exercise again on every save. |
| `list` | Shows all exercises and which are solved. |
| `run [name]` | Checks one exercise once, and makes it the current one. |
| `hint [name]` | Prints a hint. |
| `solution [name]` | Prints the reference solution, once yours passes. |
| `reset <name>` | Restores the original exercise from Git. |
| `verify` | Checks all exercises in parallel and updates your progress. |

Without a name, `run`, `hint` and `solution` use the current exercise.

## Keys in watch mode

Type the letter, then press Enter.

| Key | Action |
|---|---|
| `n` | Next unsolved exercise (once the current one passes) |
| `h` | Hint |
| `l` | List |
| `r` | Run the checks again |
| `q` | Quit |

## Resetting

`reset` takes the file from your last commit and saves what you had to
`.pythonings-backup/`. If you have committed your answers, name an earlier
revision:

```bash
uv run pythonings reset itertools1 --ref origin/main
```

Set the `NO_COLOR` environment variable to turn colours off.
