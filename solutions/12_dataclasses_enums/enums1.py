from enum import Flag, StrEnum, auto


class Color(StrEnum):
    RED = auto()
    GREEN = auto()
    BLUE = auto()


class Permission(Flag):
    READ = auto()
    WRITE = auto()
    EXECUTE = auto()


def can_edit(permission):
    return Permission.READ | Permission.WRITE in permission
