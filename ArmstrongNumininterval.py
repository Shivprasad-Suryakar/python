# Input the interval form the user
lower = int (input("Enter the lower limit of the interval: "))
lower = int (input("Enter the upper limit of the interval: "))

for num in range(lower, upper + 1):  # iterate through the numbers
    order = len(str(num))  # Find the number of digits in num
    temp_num = sum
    sum = 0

    while temp_num > 0:
        digit = temp_num % 10
        sum += digit ** order
        temp_num //=10

        # Check if num is an Armstrong number
        if num == sum:
            print