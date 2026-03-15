#find duplicates in a given string
from collections import Counter
find = "One Day I Will Be The Greatest"
char_count = Counter(find)
duplicates = {char : count for char, count in char_count.items() if count > 1}
print(duplicates)