def square(n):
    return n *n

def test_square():
    assert square(2) == 4
    assert square(-3) == 9
    assert square(0) == 0
    print("All tests passed!")

test_square()