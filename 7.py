#Armstrong no. or not --- 153 - 1**3+5**3+3**3 means n = n(d)**n+...

num = input("Enter your number: ")
n = len(num)
s = sum(int(d)**n for d in num )
if int(num) == s:
    print("Armstrong number")
else:
    print("No")

#OR

'''def Am(x):
    x = str(x)
    n = len(x)
    s = sum(int(a)**n for a in x)
    return int(x) == s

num = int(input("Enter number: ")) 
print("Armstrong No." if Am(num) else "No")'''
