"""Quiz 2: data model, dataclasses and pattern matching.

Model a tiny bank ledger.
  * `Entry` is a frozen dataclass with `kind` ("in" or "out") and `amount`.
  * `Ledger` is a Sequence of entries with an `add(entry)` method.
  * `Ledger.balance` is a property: deposits minus withdrawals, via `match`.
  * `add` raises ValueError if the balance would become negative.
"""
