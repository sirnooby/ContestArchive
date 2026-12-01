#COCI Contest 5 P1: Lozinka - 2013 (SirNooby)
possible = int(input())
passwords = []

for i in range(possible):
    password = input()
    if password[::-1] in passwords or password[::-1] == password:
        print(len(password), password[len(password)//2])
    passwords.append(password)