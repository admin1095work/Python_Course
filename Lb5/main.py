import decimal
from dataclasses import dataclass


class Money:
    def __init__(self, amount: decimal.Decimal, currency: str):
        if (amount < 0):
            raise ValueError("Amount cannot be negative")
        self.amount = amount
        self.currency = currency

    def _check_currency(self, other: "Money") -> None:
        if self.currency != other.currency:
            raise ValueError("Currency mismatch")

    def __add__(self, other: "Money") -> "Money":
        self._check_currency(other)
        return Money(self.amount + other.amount, self.currency)

    def __eq__(self, other: "Money") -> bool:
        self._check_currency(other)
        return self.amount == other.amount

    def __lt__(self, other: "Money") -> bool:
        self._check_currency(other)
        return self.amount < other.amount

    def __str__(self) -> str:
        return f"{self.amount:.2f} {self.currency}"


@dataclass(frozen=True)
class OrderItem:
    name: str
    price: Money
    quantity: int
    @property
    def total(self):
        return Money(self.price.amount * self.quantity, self.price.currency)

class Order:
    def __init__(self):
        self.__items: [OrderItem] = []

    def __check_currency(self, item: "OrderItem") -> bool:
        if len(self.__items)  < 1:
            return True
        if (self.__items[0].price.currency != item.price.currency):
            return False
        return True

    def add_item(self, item: OrderItem):
        if (self.__check_currency(item)):
            self.__items.append(item)
        else:
            raise ValueError("Currency mismatch")

    def total(self) -> Money:
        total = Money(0, currency=self.__items[0].price.currency)
        for item in self.__items:
            total += item.total
        return total



def main():
    order = Order()
    order.add_item(OrderItem("Клавиатура", Money(decimal.Decimal("4500.00"), "RUB"), quantity=1))
    order.add_item(OrderItem("Кабель USB-C", Money(decimal.Decimal("600.00"), "RUB"), quantity=2))
    try:
        order.add_item(OrderItem("Мышь", Money(decimal.Decimal("30.00"), "USD"), quantity=1))
    except ValueError as e:
        print(e)

    print(order.total())


if __name__ == '__main__':
    main()