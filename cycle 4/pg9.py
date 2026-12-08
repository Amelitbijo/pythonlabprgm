def add_numbers(*args):
    """Returns the sum of all integer arguments passed to the function."""
    return sum(args)
print("Docstring:", add_numbers.__doc__)
print("Sum (10, 20):", add_numbers(10, 20))
print("Sum (1, 2, 3, 4, 5):", add_numbers(1, 2, 3, 4, 5))
