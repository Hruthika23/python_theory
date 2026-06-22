n = [1, 2, 4, 2, 1]

for i in n:
    for j in range(4 - i):
        print(" ", end="")
    for j in range(i):
        print("* ", end="")
    print()