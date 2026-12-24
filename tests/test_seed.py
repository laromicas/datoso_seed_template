"""The definition, the golden files, and a whole run with no network."""
from pathlib import Path

from datoso.testing import check_definition, golden, run_offline

from datoso_seed_template.seed import SEED

TESTS = Path(__file__).parent


def test_definition():
    assert check_definition(SEED) == []


def test_golden(update_golden):
    """The place of each DAT; ``pytest --update-golden`` writes the files again: look at what changed."""
    assert golden(SEED, TESTS / 'golden', update=update_golden) == []


def test_run(tmp_path):
    """Fetch the saved answers of the site (``fixtures/fetch``), and process them."""
    run = run_offline(SEED, TESTS / 'fixtures' / 'fetch', tmp_path)
    assert (run.fetched.result, run.processed.exit_code) == ('ok', 0)
    assert run.downloaded == ['Acme - Console.dat']
    assert run.placed == ['Acme/Console/Acme - Console.dat']
