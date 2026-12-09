# Inheritance and dependency injection

With multiple inheritance, Python linearises the class graph into the *method
resolution order*. `super()` calls the next class in that order, which may be a
sibling rather than a parent. For the chain to complete, every class in it has to
call `super()`.

```python
class Base: ...
class Left(Base): ...
class Right(Base): ...
class Both(Left, Right): ...

[cls.__name__ for cls in Both.__mro__]  # ['Both', 'Left', 'Right', 'Base', 'object']
```

*Dependency injection* means passing a collaborator in instead of naming it
inside. It needs no framework: a constructor argument with a sensible default is
enough, and tests can pass a fake.

## Exercises

- [`mro1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/11_inheritance_di/mro1.py)
- [`di1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/11_inheritance_di/di1.py)

## Further reading

- [The MRO HOWTO](https://docs.python.org/3/howto/mro.html)
- [typing.Protocol](https://docs.python.org/3/library/typing.html#typing.Protocol)
