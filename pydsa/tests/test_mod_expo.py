from pydsa.mod_expo import mod_expo

def test_mod_expo():
	assert mod_expo(3, 23, 5) == 2
	assert mod_expo(45, 223, 11) == 1
	assert mod_expo(78, 21, 14) == 8
