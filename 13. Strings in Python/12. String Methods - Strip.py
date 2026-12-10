"""
strip() = Left and Right er Space Soriye dei
lstrip() = Only Left er Space Soriye dei
rstrip() = Only Right er Space Soriye dei

* Strip new string return kore
"""

name = "  Akash Kumar Ram  "

print(name.strip())
print(name.rstrip())
print(name.lstrip())

# Practical Example ===
website = "https://www.akashkumaram.com/"

clean_url = website.strip("https:/")
print(f"Your cleaned url is = {clean_url}")
