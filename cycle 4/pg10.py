def factorial(num):
    fact = 1
    for i in range(1, num + 1):
        fact = fact * i
    return fact
def permutation(n, r):
    return factorial(n) / factorial(n - r)
def combination(n, r):
    return factorial(n) / (factorial(r) * factorial(n - r))
n = int(input("Enter value of n: "))
r = int(input("Enter value of r: "))

if n >= r:
    p = permutation(n, r)
    c = combination(n, r)
    print("Permutation =", int(p))
    print("Combination =", int(c))
else:
    print("Error: n must be greater than or equal to r")
