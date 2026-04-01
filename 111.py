# second largest, count how many > 50, create new list with only even numbers.
nums = [12, 5, 8, 130, 44, 2, 99]

second_largest = sorted(nums)[-2]
count_greater_than_50 = sum(1 for num in nums if num > 50)
even_nums = [num for num in nums if num % 2 == 0]

print("Second largest:", second_largest)
print("Count > 50:", count_greater_than_50)
print("Even numbers:", even_nums)
