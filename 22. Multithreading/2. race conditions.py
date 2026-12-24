import threading
import time

"""
Race condition hobe niche ar 800 expected balance er jaigai 900 dekhabe.
karon akta thread dhoro minus kore 900 korlo ar akta thread o 900 value
dekhiye dilo.

- ei race condition theke  bachte hole Lock() use korbo. Ete akta thread
1000 heke 100 minus kore 900 dekhalo then ar akta thread chollo o 900 theke
abar 100 minus kore 800 korbe. Jeta amra chaichi
"""
balance = 1000
lock = threading.Lock()


def withdraw(amount):
    global balance
    with lock:
        temp = balance
        time.sleep(0.0001)
        balance = temp - amount


t1 = threading.Thread(target=withdraw, args=(100,))
t2 = threading.Thread(target=withdraw, args=(100,))

t1.start()
t2.start()

t1.join()
t2.join()

print("--Bank Transfer--")
print(f"Expected Balance 800 -> Got: {balance}")
