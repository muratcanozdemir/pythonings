"""Use the sortedness of a sorted list.

`insert_sorted` and `grade` scan linearly. Use `bisect`.
Scores below 60 are "F", from 60 "D", 70 "C", 80 "B" and 90 "A".
https://docs.python.org/3/library/bisect.html
"""


def insert_sorted(values, x):
    for i, value in enumerate(values):
        if x < value:
            values.insert(i, x)
            return
    values.append(x)


def grade(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"
