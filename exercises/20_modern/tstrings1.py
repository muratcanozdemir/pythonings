"""Template strings (Python 3.14).

A `t"..."` literal keeps the static text apart from the interpolated values, so a
function can treat the values as untrusted. Write `html` to escape every value.
https://docs.python.org/3/library/string.templatelib.html
"""

from string.templatelib import Template


def html(template: Template) -> str:
    pass  # TODO
