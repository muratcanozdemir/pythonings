# asyncio

A coroutine runs until it reaches an `await` that has to wait; only then can
others run. Concurrency comes from having several tasks in flight, not from
`async def` itself.

| Need | Tool |
|---|---|
| results of several awaitables | `gather` |
| tasks that live and die together | `TaskGroup` |
| a time limit | `timeout` |
| a cap on parallel work | `Semaphore` |
| a blocking function | `to_thread` |

Never swallow `CancelledError`: timeouts and task groups depend on it. On 3.14,
`python -m asyncio ps <pid>` shows the tasks of a running program.

## Exercises

- [`asyncio1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/18_asyncio/asyncio1.py)
- [`asyncio2`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/18_asyncio/asyncio2.py)
- [`asyncio3`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/18_asyncio/asyncio3.py)
- [`asyncio4`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/18_asyncio/asyncio4.py)
- [`asyncio5`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/18_asyncio/asyncio5.py)

## Further reading

- [asyncio](https://docs.python.org/3/library/asyncio.html)
