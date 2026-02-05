year = int(input("Enter a year: "))

# Dividend by 100 means century year (ending wiht 100)
# cnetury year dividend by 400 is leap year
if (year % 400 == 0) and (year % 100 == 0):
  print("{0} is a leap year". format(year))

# not dividend  by 100 means not a century year
# year dividend by 4 is a leap year
elif (year % 4==0) and (year % 100 != 0):
  print("{0} is a leap year".format(year))

# if not dividend by both 400 (century year) and 4 (not century year)
# year is not leap year
else:
 print("{0} is not a leap year". 
      format(year)) 
 
