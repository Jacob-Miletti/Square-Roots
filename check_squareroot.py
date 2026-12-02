import math

from squareroot import sqrt_binomial


number = float(input("Enter a non-negative number to check: "))
series_result = sqrt_binomial(number)
built_in_result = math.sqrt(number)
difference = abs(series_result - built_in_result)

print("Binomial series:", series_result)
print("Built-in square root:", built_in_result)
print("Absolute difference:", difference)

if difference <= 0.0000000001:
    print("The results are within 1e-10.")
else:
    print("The results differ by more than 1e-10.")
