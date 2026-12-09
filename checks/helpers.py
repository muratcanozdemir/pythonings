"""Source inspection, for exercises where correct output alone is not the point."""

import ast
import os
from pathlib import Path

from mypy import api

LOOPS = (ast.For, ast.AsyncFor, ast.While)


def _tree(module) -> ast.Module:
    return ast.parse(Path(module.__file__).read_text(encoding="utf-8"))


def source_of(module, name: str) -> ast.AST:
    """Find the function or class called ``name``; dots reach into classes."""
    node: ast.AST = _tree(module)
    for part in name.split("."):
        node = next(
            child
            for child in node.body
            if isinstance(child, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef)
            and child.name == part
        )
    return node


def contains(module, name: str, *kinds: type[ast.AST]) -> bool:
    return any(isinstance(node, kinds) for node in ast.walk(source_of(module, name)))


def references(module, name: str) -> set[str]:
    """Every name and dotted name mentioned inside ``name``, decorators included."""
    found = set()
    for node in ast.walk(source_of(module, name)):
        if isinstance(node, ast.Name):
            found.add(node.id)
        elif isinstance(node, ast.Attribute):
            found.add(node.attr)
            found.add(ast.unparse(node))
    return found


def mypy_errors(path: Path) -> str:
    """Type check one file in strict mode and return the report, empty when clean."""
    report, errors, status = api.run(
        [str(path), "--strict", "--no-incremental", f"--cache-dir={os.devnull}"]
    )
    return "" if status == 0 else report + errors
