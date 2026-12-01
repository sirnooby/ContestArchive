#COCI Contest 1 P1: Tarifa - 2016 (SirNooby)
megabytes = int(input())
months = int(input())

count = megabytes

for i in range(months):
    used = int(input())
    count += (megabytes - used)

print(count)
