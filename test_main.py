import pytest
from main import ShoppingCart, RegularDiscount, VIPDiscount

def test_regular_discount():
    cart = ShoppingCart(RegularDiscount())
    assert cart.checkout(100.0) == 90.0

def test_vip_discount():
    cart = ShoppingCart(VIPDiscount())
    assert cart.checkout(100.0) == 80.0

# Görev 6: GitHub Actions'da 'падающий тест' (başarısız test) göstermek için hatalı bir test:
def test_failing_discount():
    cart = ShoppingCart(RegularDiscount())
    # Bilerek yanlış hesaplama veriyoruz (90 olmalı ama 50 yazdık)
    assert cart.checkout(100.0) == 50.0