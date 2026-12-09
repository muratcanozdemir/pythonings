from html import escape
from string.templatelib import Interpolation, Template, convert


def html(template: Template) -> str:
    parts = []
    for part in template:
        match part:
            case str():
                parts.append(part)
            case Interpolation(value=value, conversion=conversion, format_spec=spec):
                if conversion:
                    value = convert(value, conversion)
                parts.append(escape(format(value, spec)))
    return "".join(parts)
