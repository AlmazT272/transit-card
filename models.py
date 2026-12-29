class Card:
    """Көлік картасы класы."""

    def __init__(self, number, balance=0, trips=0):
        if not str(number).strip():
            raise ValueError("number бос болмауы керек")
        self._number = number
        self._balance = balance
        self._trips = trips

    def pay(self, amount):
        if self._balance >= amount:
            self._balance -= amount
            self._trips += 1
            return True
        return False

    def __str__(self):
        return f"Card({self._number}): balance={self._balance}, trips={self._trips}"
