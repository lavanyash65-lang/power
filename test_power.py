from power import power
def test_zero():
    assert power(0, 0) == 1
def test_positive():
    assert power(2, 1) == 2
    def test_negative():
        assert power(2, -1) == 0.5