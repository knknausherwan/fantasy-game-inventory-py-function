# Fantasy Game Inventory

A Python implementation of the **Fantasy Game Inventory** exercise, modeling a player's inventory as a dictionary mapping item names (`str`) to quantities (`int`) and printing a formatted summary with input validation.

## Features

- Displays each item stack as `<quantity> <item_name>` along with the total item count.
- Validates that the inventory is a `dict`, keys are `str`, and values are `int` (excluding `bool` subclasses).
- Includes NumPy-style docstring documentation.

## Project Structure

```text
.
├── inventory.py   # Contains display_inventory() and example usage
└── README.md
```

## Usage

```python
from inventory import display_inventory

stuff = {
    "rope": 1,
    "torch": 6,
    "gold coin": 42,
    "dagger": 1,
    "arrow": 12,
}

display_inventory(stuff)
```

### Example Output

```text
Inventory:
1 rope
6 torch
42 gold coin
1 dagger
12 arrow
Total number of items: 62
```

## Validation & Edge Cases

- Non-`dict` inputs or invalid key/value types return `False`.
- Guard against `bool` values (`isinstance(v, bool)`) since `bool` inherits from `int` in Python.
- Decide whether negative item counts should be rejected (`v < 0`) depending on your game rules.
