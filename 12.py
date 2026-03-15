# find longest consecutive occurrence of integers in array.
array = [34,43,343,1,2,56,2,4,3,100,5]
s = set(array)
count = 0
for n in s:
    if n -1 not in s:
        length = 1
        while n + length in s:
            length += 1
        if length > count:
            count = length

print(count)