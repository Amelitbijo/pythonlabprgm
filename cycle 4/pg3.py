def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True
n = int(input("Enter the value of n: "))
count = 0
number = 1
while count < n:
    number += 1
    if is_prime(number):
        count += 1
print(f"The {n}th prime number is: {number}")

