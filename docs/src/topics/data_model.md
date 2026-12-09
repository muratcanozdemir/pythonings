# The data model

Python's syntax calls special methods: `len(x)` calls `__len__`, `x == y` calls
`__eq__`, `x[i]` calls `__getitem__`. Implement them and your objects work with
the language and the standard library.

| You want | Provide |
|---|---|
| a readable representation | `__repr__` |
| value equality, set membership | `__eq__` and `__hash__` |
| `with` | `__enter__` and `__exit__` |
| a sequence | `collections.abc.Sequence` |
| managed attributes | a descriptor |

Return `NotImplemented` (not `False`) from a comparison with a foreign type, so
Python can ask the other operand. Objects that are equal must have equal hashes,
and a hash must not change during an object's life.

## Exercises

- [`datamodel1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/10_data_model/datamodel1.py)
- [`datamodel2`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/10_data_model/datamodel2.py)
- [`descriptors1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/10_data_model/descriptors1.py)
- [`slots1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/10_data_model/slots1.py)

## Further reading

- [Data model](https://docs.python.org/3/reference/datamodel.html)
- [Descriptor guide](https://docs.python.org/3/howto/descriptor.html)
- [collections.abc](https://docs.python.org/3/library/collections.abc.html)
