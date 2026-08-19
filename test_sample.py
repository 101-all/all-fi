def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


class TestMath:
    def test_add(self):
        assert add(2, 3) == 5
        assert add(-1, 1) == 0
        assert add(0, 0) == 0

    def test_subtract(self):
        assert subtract(5, 3) == 2
        assert subtract(0, 0) == 0
        assert subtract(3, 5) == -2


if __name__ == "__main__":
    t = TestMath()
    t.test_add()
    t.test_subtract()
    print("All tests passed.")
