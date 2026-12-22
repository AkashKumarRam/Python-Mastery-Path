import os
from pathlib import Path

"""If you want to create file or folder using os or pathlib. Os is older
way and pathlib is modern technique"""

# os.mkdir("new_folder")
# Path("new_folder_1").mkdir()

"""remove permanently delete kore dei file ke. Er delete kora file
 recycle bean teu paoa jabena"""

# os.remove("hey.txt")
# Path("hi.txt").unlink()


# os.rename("hey.txt", "welcome.txt")
# Path("hi.txt").rename("greeting.txt")


# for f in os.listdir("."):
#     print(f)

for f in Path(".").iterdir():
    print(f)
