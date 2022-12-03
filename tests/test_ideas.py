from src import generate_seed


def test_generate_seed_returns_string():
    seed = generate_seed()
    assert isinstance(seed, str)
    assert seed.startswith("Build")
