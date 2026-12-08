limit = int(input("Enter the upper limit: "))
numbers = list(range(1, limit + 1))
multiples = list(filter(lambda x: x % 3 == 0, numbers))
print("Multiples of 3:", multiples)
