import pytest

@pytest.mark.smoke
@pytest.mark.parametrize("a, b, expected", [(1,1,2), (10,10,20), (-10,20,10), (0,0,0)])
def test_sum(create_calc, a, b, expected):
    assert create_calc.sum(a,b) == expected

@pytest.mark.smoke
@pytest.mark.parametrize("a, b, expected", [(1,1,0), (10,20,-10), (-10,20,-30), (0,0,0)])
def test_subtract(create_calc, a, b, expected):
    assert create_calc.subtract(a,b) == expected

@pytest.mark.divide_positive
@pytest.mark.parametrize("a,b,expected", [(4,2,2), (3,2, 1.5), (4, -2, -2)])
def test_divide(create_calc, a, b, expected):
    assert create_calc.divide(a,b) == expected

@pytest.mark.divide_exception
@pytest.mark.parametrize("a, b", [(4,0),(4, "hello"),("hello", 4)])
def test_divide_exc(create_calc, a, b):
    with pytest.raises(Exception):
        create_calc(a,b)

@pytest.mark.skip(reason="Не все тестовые данные еще готовы")
@pytest.mark.parametrize("a, expected", [(2, 4), (-2, 4), (0, 0)])
def test_quad(create_calc, a, expected):
    assert create_calc.quad(a) == expected

@pytest.mark.xfail(reason="баг еще не пофикшен")
@pytest.mark.parametrize("a,b,expected", [(2,2,4), (1,1,1), (2,0, 0), (-3,-3, 9)])
def test_multiply(create_calc, a, b, expected):
    assert create_calc.multiply(a,b) == expected

