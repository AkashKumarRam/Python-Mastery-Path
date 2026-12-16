class Bank:

    def __init__(self, name: str, balance: int) -> None:

        self.name = name

        """
        __ dile attribute ta private hoye jai, etake class er baire access 
        kora jaina kintu class er bhetore etake access kore changes kora jai
        """
        self.__balance = balance

    def deposit(self, amount: int):
        if amount <= 0:
            return f"You are entering Invalid amount = {amount}"
        else:
            self.__balance += amount

    def get_balance(self) -> int:
        return self.__balance


bank1 = Bank("Akash", 1000)
print(bank1.get_balance())

bank1.deposit(500)
print(bank1.get_balance())

"""
 Name Mangling = Python strict kono data hiding nei. Amra
 private value keu baire theke access korte parbo. Python private value ke
 internally nije theke onno name e save kore dei. Amra jodi sei name ta
 jante pari tahole amra private value keu access korte parbo. Private value
 actually developer er bojhar sarthe thake je ei value take baire theke
 access korte na. Eije python nije theke private value te name change kore
 dei eke amra Name Mangling boli
"""
# print(bank1._Bank__balance)
