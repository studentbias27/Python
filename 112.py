# - second lagest , count how many > 50 , create new only even.
nums = [12, 5, 8, 130, 44, 2, 99, 120,98]
x = sorted(nums)
print(x[-2])
count = sum(1 for num in nums if num > 50)
print(count)

new_list = [ num for num in nums if num % 2 == 0]
print(new_list)