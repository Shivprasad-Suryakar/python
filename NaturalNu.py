limit = int(input("Enter the limit: "))
1
sum = 0

for i in range(1, limit + 1):
    sum += i

    print("The sum of natural number up to", limit, "is:", sum)