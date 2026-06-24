from abc import ABC, abstractmethod

# Strateji Arayüzü
class DiscountStrategy(ABC):
    @abstractmethod
    def apply_discount(self, amount: float) -> float:
        pass

# Gerçek Dünya Stratejisi 1: Normal Müşteri ( %10 İndirim )
class RegularDiscount(DiscountStrategy):
    def apply_discount(self, amount: float) -> float:
        return amount * 0.9

# Gerçek Dünya Stratejisi 2: VIP Müşteri ( %20 İndirim )
class VIPDiscount(DiscountStrategy):
    def apply_discount(self, amount: float) -> float:
        return amount * 0.8

# Bağlam (Context) Sınıfı: Alışveriş Sepeti
class ShoppingCart:
    def __init__(self, strategy: DiscountStrategy):
        self.strategy = strategy

    def checkout(self, amount: float) -> float:
        return self.strategy.apply_discount(amount)