from greet import greet


def test_greet_returns_expected_message():
    assert greet("world") == "Hello, world!"


def test_greet_with_different_name():
    assert greet("Claude") == "Hello, Claude!"
