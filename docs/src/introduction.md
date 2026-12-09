# Introduction

Rust has [rustlings](https://github.com/rust-lang/rustlings) and Zig has
[ziglings](https://codeberg.org/ziglings/exercises/). **pythonings** brings the same
way of learning to Python, for people who already write it and want to write it well.

Each exercise is a small program that works badly, or not at all. You fix it, the
checks run as you save, and you move on.

## What makes a check pass

Correct output is often not enough here. A triple nested loop and
`itertools.product` return the same list, so some checks also look at *how* you
solved it: they read your code, count calls, measure concurrency or run
`mypy --strict`. Every exercise fails as shipped and has a reference solution
that passes; the project's tests enforce both.

## What is covered

68 exercises in 22 groups, from comprehensions and generators through the data
model, typing and `asyncio`, to the additions of Python 3.14. Start with
[Getting started](getting-started.md).
