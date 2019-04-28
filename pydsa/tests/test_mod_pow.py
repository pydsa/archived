from pydsa.mod_pow import mod_pow


def test_mod_pow():
    assert mod_pow(3, 2, 2) == 1
    assert mod_pow(60, 1000000000, 100001) == 65572
