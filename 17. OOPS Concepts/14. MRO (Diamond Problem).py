"""
Method Resolution Order(MRO)
"""


class A:
    def hello(self):
        print("A")


class B(A):

    def hello(self):
        print("B")


class C(A):

    def hello(self):
        print("C")


class D(B, C):
    pass


d = D()
d.hello()

# Eta janiye dei kake amra agey priority debo
print(D.__mro__)
