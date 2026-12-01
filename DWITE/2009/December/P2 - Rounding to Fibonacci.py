#DWITE Round 3 Problem 2: Rounding to Fibonacci - 2009 (SirNooby)
for i in range(5):
    number = int(input())

    a, b = 0, 1

    while True:
        a, b = b, a + b

        if a <= number <= b:
            break

    distanceA = abs(number - a)
    distanceB = abs(number - b)

    if distanceA >= distanceB:
        print(b)
    elif distanceB > distanceA:
        print(a)