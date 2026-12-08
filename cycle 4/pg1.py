def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)
terms = int(input("Enter the number of terms: "))
print("Fibonacci series:")
for i in range(terms):
        print(fib(i), end=" ")
