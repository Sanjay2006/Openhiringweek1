# Program 5: Find the sum of first N natural numbers using a loop
n = int(input("Enter a positive integer: "))

total = 0
for number in range(1, n + 1):
    total += number

print("Sum of first", n, "natural numbers is:", total)
