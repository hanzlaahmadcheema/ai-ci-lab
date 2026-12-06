import pytest
from app.inventory import add_stock, low_stock, remove_stock


@pytest.mark.core
def test_add_stock_new_and_existing():
    stock = {"pen": 5}
    assert add_stock(stock, "pen", 3) == 8
    assert add_stock(stock, "book", 4) == 4


@pytest.mark.core
def test_remove_stock_valid():
    stock = {"pen": 10}
    assert remove_stock(stock, "pen", 4) == 6
    assert stock["pen"] == 6


@pytest.mark.core
def test_low_stock_filters_correctly():
    stock = {"pen": 2, "book": 10, "eraser": 4}
    assert low_stock(stock, 5) == ["eraser", "pen"]


def test_remove_stock_exceeds_raises():
    stock = {"pen": 3}
    with pytest.raises(ValueError):
        remove_stock(stock, "pen", 5)


def test_remove_stock_missing_item_raises():
    stock = {}
    with pytest.raises(ValueError):
        remove_stock(stock, "notebook", 1)


def test_non_positive_qty_raises():
    stock = {"pen": 5}
    with pytest.raises(ValueError):
        add_stock(stock, "pen", 0)
    with pytest.raises(ValueError):
        remove_stock(stock, "pen", -2)
