# Library Manager

A campus library program for lending books, magazines and DVDs. It needs Python 3.12 or later and no external packages.

```bash
python3 main.py
```

## Reflection

**Why is `LibraryItem` abstract, and what happens if `DVD` forgets to write `late_fee()`?**

`LibraryItem` only describes what all items share; there is no such thing as a plain "item", and it cannot know the daily fee rate. Marking `late_fee()` with `@abstractmethod` forces every child class to write its own. If `DVD` forgets, Python raises a `TypeError` as soon as we try to create a `DVD` object.

**What happens when you read `item.__available` from outside the class, and why do we use `is_available()` instead?**

Python raises an `AttributeError`, because a name starting with two underscores is renamed internally to `_LibraryItem__available` (name mangling). `is_available()` lets outside code read the status without setting it directly, so changes go through `mark_borrowed()` and `mark_returned()`.

**What is the difference between `LibraryItem.total_items` and `self.title`?**

`LibraryItem.total_items` is a class attribute: there is one copy, shared by all items, and it counts how many have been created. `self.title` is an instance attribute, so each object has its own value.
