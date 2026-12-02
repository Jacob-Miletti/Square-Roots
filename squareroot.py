def sqrt_binomial(n):
    """Return the square root of a non-negative number using a binomial series."""
    if n < 0:
        raise ValueError("square root is undefined for negative numbers")
    if n == 0:
        return 0

    value = n
    scale = 1.0

    while value >= 4:
        value = value / 4
        scale = scale * 2
    while value < 1:
        value = value * 4
        scale = scale / 2

    if value > 1.5:
        value = value / 4
        scale = scale * 2

    offset = value - 1
    total = 1.0
    term = 1.0
    index = 0

    while True:
        index = index + 1
        term = term * offset * (0.5 - (index - 1)) / index
        total = total + term

        contribution = term * scale
        if contribution < 0:
            contribution = -contribution
        if contribution <= 0.00000000000001:
            break

    return scale * total


if __name__ == "__main__":
    number = float(input("Enter a non-negative number: "))
    print("Square root:", sqrt_binomial(number))