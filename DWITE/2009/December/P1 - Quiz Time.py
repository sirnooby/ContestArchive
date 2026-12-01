#DWITE Round 3 Problem 1: Quiz Time - 2009 (SirNooby)
answers = [""] * 5

for i in range(5):
    answer = input()
    slot = int(input())
    answers[slot - 1] = answer

for v in answers:
    print(v)