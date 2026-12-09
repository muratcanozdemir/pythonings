from annotationlib import Format, get_annotations


def annotation_names(function):
    return get_annotations(function, format=Format.STRING)
