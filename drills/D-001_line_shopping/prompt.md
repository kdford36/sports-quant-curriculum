# D-001: Line shopping

**Type:** Python core. **Target time:** 15 minutes.

**Rules:** start a timer. Create `solution.py` in this folder, blank. No AI, no autocomplete, and no copying from other code in this repo. The official Python docs are fine.

## Data

A quote is one book's price on one side of one game. `price` is in American odds, or `None` if the book has no price up.

```python
quotes = [
    {"game": "LAL@PHX", "side": "LAL", "book": "draftkings", "price": -110},
    {"game": "LAL@PHX", "side": "LAL", "book": "fanduel", "price": -105},
    {"game": "LAL@PHX", "side": "LAL", "book": "betmgm", "price": None},
    {"game": "LAL@PHX", "side": "PHX", "book": "draftkings", "price": -110},
    {"game": "LAL@PHX", "side": "PHX", "book": "fanduel", "price": -115},
    {"game": "LAL@PHX", "side": "PHX", "book": "betmgm", "price": 100},
]
```

Prices are never strictly between -100 and +100, and even money is always written `100`, never `-100`.

## Task

Write these two functions.

### `best_prices(quotes)`

Return a dict with one entry for each `(game, side)` that has at least one price. The value is `(book, price)` for the quote that pays the bettor the most per dollar risked.

- Skip quotes whose price is `None`. A `(game, side)` with no prices at all does not appear.
- If two books tie, keep the one that comes first in `quotes`.
- Do not change `quotes`.

```python
best_prices(quotes) == {
    ("LAL@PHX", "LAL"): ("fanduel", -105),
    ("LAL@PHX", "PHX"): ("betmgm", 100),
}
```

### `quote_counts(quotes)`

Return a dict from each book to the number of quotes it has with a price. Every book that appears in `quotes` gets an entry, even if its count is 0.

```python
quote_counts(quotes) == {"draftkings": 2, "fanduel": 2, "betmgm": 1}
```

## When you finish

Stop the timer and tell me your time. I'll add the tests to this folder and you'll run them:

```bash
uv run pytest drills/D-001_line_shopping
```
