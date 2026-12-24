# This is how threading works
import time
import threading


# Threading er jonno parallely 2 to task running hoi. Jodi 3 ta task ache
# akta task khotom hote 2 second somoi lage tahole sei 3 ta task ke
# 3 ta threading baniye dile 2 second ei 3 ta task perform hoye jabe 6
# second somoi lagbena
def task(name):
    print(f"{name} task is running\n")
    # Erpor ami chai 2 second er jonno program take dar korate
    time.sleep(2)
    print(f"{name} task is Finished\n")


print("Main Program START")
# Ekhane akta thread baniye nijer kaj korte thaklo ar totokhon baki program
# chaliye dilo
t1 = threading.Thread(target=task, args=("cooking",))
t2 = threading.Thread(target=task, args=("baking",))
t3 = threading.Thread(target=task, args=("coding",))
t1.start()
t2.start()
t3.start()
"""
join() = Eta ki kore je ei task ta jotokhon ta finished hobe totokhon er
nicher kono code cholbe na.
"""
t1.join()
t2.join()
t3.join()
print("Main Program END")
