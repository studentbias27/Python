'''Sum of digits of given integer''' # 389 = 20

num = -423
neg = num < 0
num = abs(num)
sum = 0
while num >= 10:
    digit = num % 10
    sum += digit 
    num //= 10
if neg:
    result = sum - num
else:
    result = sum +num
print("result:", result)





