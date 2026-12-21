class InsufficientFundsError(Exception):
    pass


def withdraw_money(balance, withdraw_amount):
    if balance < withdraw_amount:
        raise InsufficientFundsError("Not enough balance")
    print(f"Remaining balance = {balance-withdraw_amount}")


try:
    withdraw_money(2000, 1000)
except InsufficientFundsError as e:
    print(f"Error name = {type(e).__name__}")
    print(f"Error is = {e}")
except Exception as e:
    print(f"Error name = {type(e).__name__}")
    print(f"Error is = {e}")
