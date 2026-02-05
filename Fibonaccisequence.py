# # # THe Fibaonacci sequence is a series of numbers where each number is the sum
#  of two  preceding ones, typically starting with 0 and 1. So, the sequence 
# begins with  0  and 1, and the next number is obtained by adding the previous two 
# number. This  pattern continues indefinitely, generating a sequence that looks like
# this:
# 0,1,1,2,3,5,8,13,21,34,55,89,144, and so on.
# Mathematically, the Fibonacci sequence can be defined using the following 
# recurrence relation:

# F(0) = 0 f(1) = 1 F(n) = F(n-1) + F(n-2)forn > 

nterms = int(input("How many terms? "))

# First two terms
n1, n2 = 0, 1
count = 0

# check if the number of terms is valid
if nterms <= 0:
    print("Please enter a positive number")

    # if there is only one term, return n1
elif nterms == 1:
    print("Fibonacci sequence upto", nterms, ":")
    print(n1)

    # Generate fibonacci sequence
else:
    print("Fibonaci sequence: ")
    while count < nterms:
        print(n1)
        nth = n1 + n2

        # Update values
        n1 = n2
        n2 = nth
        count += 1