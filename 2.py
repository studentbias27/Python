# prime or not.
import math

num = int(input("Enter your number:"))
s = math.sqrt(num)
for i in range(2, int(s) + 1):
    if num % i == 0:
        print("Not a prime number")
        break
else:
    print("Prime number")