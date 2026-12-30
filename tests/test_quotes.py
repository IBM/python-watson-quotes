import random

import pytest

import watson_quotes
from watson_quotes import QUOTES, all_quotes, by_author, random_quote
from watson_quotes.cli import main


def test_quotes_not_empty_and_well_formed():
    assert len(QUOTES) >= 5
    assert all(q.text and q.author for q in QUOTES)


def test_all_quotes_returns_copy():
    result = all_quotes()
    result.clear()
    assert len(all_quotes()) == len(QUOTES)


def test_by_author_case_insensitive():
    results = by_author("watson")
    assert results
    assert all("watson" in q.author.lower() for q in results)


def test_by_author_no_match():
    assert by_author("nobody-at-all") == []


def test_random_quote_deterministic_with_rng():
    assert random_quote(random.Random(1)) == random_quote(random.Random(1))
    assert random_quote() in QUOTES


def test_str_format():
    q = QUOTES[0]
    assert str(q) == f'"{q.text}" - {q.author}'


def test_version():
    assert watson_quotes.__version__ == "0.1.0"


def test_cli_prints_all(capsys):
    assert main([]) == 0
    out = capsys.readouterr().out
    assert len(out.strip().splitlines()) == len(QUOTES)


def test_cli_random(capsys):
    assert main(["--random"]) == 0
    assert len(capsys.readouterr().out.strip().splitlines()) == 1


def test_cli_author_filter(capsys):
    assert main(["-a", "Gerstner"]) == 0
    assert "Gerstner" in capsys.readouterr().out


def test_cli_unknown_author(capsys):
    assert main(["-a", "nobody-at-all"]) == 1
    assert "No quotes found" in capsys.readouterr().err


def test_cli_bad_flag():
    with pytest.raises(SystemExit):
        main(["--bogus"])
