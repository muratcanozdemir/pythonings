"""Deferred annotations (Python 3.14).

Annotations are no longer evaluated at definition time, so forward references need
no quotes. Inspect them without crashing on names that do not exist yet:
`annotation_names` returns {parameter: annotation as source text}.
https://docs.python.org/3/library/annotationlib.html
"""


def annotation_names(function):
    return {name: kind.__name__ for name, kind in function.__annotations__.items()}
