class Money:
    def __init__(self, amount):
        self.amount = amount

    # __eq__ = 2 ta object equal ache kina check kore
    def __eq__(self, other):
        return self.amount == other.amount

    # __lt__ = Object a less than object b ache kina eta check kore
    def __lt__(self, other):
        return self.amount < other.amount

    # __le__ = Object a lest tha equal to Object b ache kina check kore
    def __le__(self, other):
        return self.amount <= other.amount

    # __gt__ = Object a object b er theke boro kina check kore
    def __gt__(self, other):
        return self.amount > other.amount

    # __ge__ = Object a object b er theke boro othoba equal kina check kore
    def __ge__(self, other):
        return self.amount >= other.amount


a = Money(100)
b = Money(200)
print(a == b)
print(a < b)
print(a <= b)
print(a > b)
print(a >= b)
