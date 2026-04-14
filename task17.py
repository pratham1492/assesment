def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact
def odd_series(n):
    s = 0
    for i in range(1, n + 1, 2):
        s = s + (i**2) / factorial(i)
    return s
def even_series(n):
    s = 0
    for i in range(2, n + 1, 2):
        s = s + (i**2) / factorial(i)
    return s
n = int(input("Enter value of n: "))
print("Odd series sum=", odd_series(n))
print("Even series sum=", even_series(n))