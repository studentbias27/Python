Ex = "I am the Best!"
rev_Ex = ""
i = len(Ex) - 1
while i >=0:
    rev_Ex = rev_Ex + Ex[i]
    i -= 1
print(rev_Ex)

array = ["I am the Best!", "Ayush", "Bora"]
i,j = 0, (len(array) - 1)
while i<j:
    array[i], array[j] = array[j], array[i]
    i += 1
    j -= 1
print(array)