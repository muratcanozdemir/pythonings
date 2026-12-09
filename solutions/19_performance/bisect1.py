from bisect import bisect_right, insort


def insert_sorted(values, x):
    insort(values, x)


def grade(score):
    return "FDCBA"[bisect_right([60, 70, 80, 90], score)]
