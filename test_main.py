import pytest
from main import ShoppingCart, RegularDiscount, VIPDiscount

def test_regular_discount():
    cart = ShoppingCart(RegularDiscount())
    assert cart.checkout(100.0) == 90.0

def test_vip_discount():
    cart = ShoppingCart(VIPDiscount())
    assert cart.checkout(100.0) == 80.0

