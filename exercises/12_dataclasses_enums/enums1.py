"""Stop passing magic strings around.

Define `Color` as a StrEnum (RED, GREEN, BLUE with lower-case values) and
`Permission` as a Flag (READ, WRITE, EXECUTE). Then `can_edit` is true only when
both READ and WRITE are granted.
https://docs.python.org/3/library/enum.html
"""

Color = None  # TODO
Permission = None  # TODO


def can_edit(permission):
    return permission == "rw"
