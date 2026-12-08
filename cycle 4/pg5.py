terms = int(input("Enter the number of terms: "))
powers_of_2 = list(map(lambda x: 2 ** x, range(terms)))
for i in range(terms):
    print(f"2 raised to power {i} is {powers_of_2[i]}")
