"""Hidden tests for D-001 (shown after the attempt)."""

import copy

from solution import best_prices, quote_counts

QUOTES = [
    {"game": "LAL@PHX", "side": "LAL", "book": "draftkings", "price": -110},
    {"game": "LAL@PHX", "side": "LAL", "book": "fanduel", "price": -105},
    {"game": "LAL@PHX", "side": "LAL", "book": "betmgm", "price": None},
    {"game": "LAL@PHX", "side": "PHX", "book": "draftkings", "price": -110},
    {"game": "LAL@PHX", "side": "PHX", "book": "fanduel", "price": -115},
    {"game": "LAL@PHX", "side": "PHX", "book": "betmgm", "price": 100},
]


def q(game, side, book, price):
    return {"game": game, "side": side, "book": book, "price": price}


def test_example_from_prompt():
    assert best_prices(QUOTES) == {
        ("LAL@PHX", "LAL"): ("fanduel", -105),
        ("LAL@PHX", "PHX"): ("betmgm", 100),
    }
    assert quote_counts(QUOTES) == {"draftkings": 2, "fanduel": 2, "betmgm": 1}


def test_plus_money_beats_minus_and_bigger_plus_is_better():
    quotes = [q("G", "A", "a", -105), q("G", "A", "b", 120), q("G", "A", "c", 150),
              q("G", "A", "d", 100)]
    assert best_prices(quotes) == {("G", "A"): ("c", 150)}


def test_less_negative_is_better():
    quotes = [q("G", "A", "a", -250), q("G", "A", "b", -200), q("G", "A", "c", -400)]
    assert best_prices(quotes) == {("G", "A"): ("b", -200)}


def test_tie_keeps_the_first_book():
    quotes = [q("G", "A", "x", -110), q("G", "A", "y", -110), q("G", "A", "z", -120)]
    assert best_prices(quotes) == {("G", "A"): ("x", -110)}


def test_side_with_no_prices_is_left_out():
    quotes = [q("G", "A", "x", None), q("G", "B", "x", 130)]
    assert best_prices(quotes) == {("G", "B"): ("x", 130)}


def test_several_games_are_kept_apart():
    quotes = [q("G1", "A", "x", 110), q("G2", "A", "y", -120), q("G1", "A", "y", 105)]
    assert best_prices(quotes) == {("G1", "A"): ("x", 110), ("G2", "A"): ("y", -120)}


def test_empty_input():
    assert best_prices([]) == {}
    assert quote_counts([]) == {}


def test_book_with_only_missing_prices_counts_zero():
    quotes = [q("G", "A", "x", None), q("G", "B", "x", None), q("G", "A", "y", -110)]
    assert quote_counts(quotes) == {"x": 0, "y": 1}


def test_input_is_not_changed():
    before = copy.deepcopy(QUOTES)
    best_prices(QUOTES)
    quote_counts(QUOTES)
    assert QUOTES == before
