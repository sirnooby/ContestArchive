#COCI Contest 2 P1: Go - 2016 (SirNooby)
species = int(input())

total = 0
most = ["", 0]

for i in range(species):
    name = input()
    needed, candies = map(int, input().split())

    evolutions = 0

    while True:
        if candies >= needed:
            evolutions += 1
            total += 1
            candies -= needed
            candies += 2
        else:
            if evolutions > most[1]:
                most[0] = name
                most[1] = evolutions
            break

print(total)
print(most[0])