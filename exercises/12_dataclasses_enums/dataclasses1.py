"""Let `dataclass` write the boilerplate.

Turn `Task` into a dataclass: a required `title`, a list of `tags` that is empty
by default, and `done` defaulting to False.
https://docs.python.org/3/library/dataclasses.html
"""


class Task:
    def __init__(self, title, tags=[], done=False):
        self.title = title
        self.tags = tags
        self.done = done
