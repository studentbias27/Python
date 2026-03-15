# Reverse an array
array = [1,2,3,4,5]
print(array[::-1])

char = ["a", "b", "c"]
print(char[::-1])

array1 = ["a", "b", "c"]
i, j = 0, (len(array1) -1)
while i < j:
    array1[i], array1[j] = array1[j], array1[i]
    i += 1
    j -= 1
print(array1)