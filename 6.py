# fibonaci series---  
def fib(x):
    if x <= 1:
        return x
    else:
        return fib(x-1) + fib(x-2)
print(fib(5))

'''def fact(n):
    if n ==0 or n == 1:
        return 1 
    else:
        return n * fact(n-1)
print(fact(0))'''

