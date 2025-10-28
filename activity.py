n = int(input("Enter a positive integer for table size: "))

print("---+" + n * "-")

for row in range(1, n + 1):
    print(row, "|", end="")
    for col in range(1, n + 1):
        print(row * col, "|", end="")
    print()

print("Grid Complete!")