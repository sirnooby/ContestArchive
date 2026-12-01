#DWITE Round 3 Problem 3: Binary Test Strings 2 - 2009 (SirNooby)
for case in range(5):
    number = input()
    count = 0

    for i in range(2 ** 8):
        binary = format(i, "08b")

        if number not in binary:
            for v in binary:
                if v == "1":
                    count += 1
    
    print(count)