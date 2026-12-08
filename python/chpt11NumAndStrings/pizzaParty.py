##
# Zander Borrelli
# Pizza Party Planner Project
##

# Hand Calculations / Pseudo Code

# number of guesets = 23
# slices eaten per person = 3
# slices per pizza = 8
# cost per pizza = $12.99
# Sales Tax = 8% (0.08)
# Jordan total cash = $140

# number of slices eaten = number of guests * slices per person
# 23 * 3 = 69
#
# Number of pizzas needed = number of slices eaten / slices per pizza (round up)
# 69 / 8 = 8.625 ROUND UP --> 9 whole pizzas
#
# Slices leftover = number of pizzas needed * slices per pizza - number of slices eaten
#
# subtotal = number of pizzas needed * cost of pizza
# 9 x $12.99 = $116.91
#
# taxValue = subtotal x Sales Tax (as a decimal --> sales tax / 100, 
# rounded to the hundredths place)
# $116.91 * 0.08 = $9.3528 ROUND UP --> $9.35
#
# Total Cost = subtotal + tax value
# $116.91 + #9.35 = 126.26
#
# Leftover change = Jordan's total cash amount - total cost
# $140 - $126.26 = $13.74
#
# Program Code
import math

numGuests = 23
slicesPerPerson = 3
slicesPerPizza = 8
costPerPizza = 12.99
salesTax = 0.08
jordanTotalCash = 140


# Calculate the number of slices eaten
numSlicesEaten = numGuests * slicesPerPerson

# Calculate the number of pizzas needed (round up)
numPizzasNeeded = math.ceil(numSlicesEaten / slicesPerPizza)

# Calculate the total number of slices available
totalSlices = numPizzasNeeded * slicesPerPizza

# Calculate the number of slices leftover
numSlicesLeftover = (numPizzasNeeded * slicesPerPizza) - numSlicesEaten

# Calculate the subtotal
subtotal = round(numPizzasNeeded * costPerPizza, 2)

# Calculate the tax value
taxValue = round(subtotal * salesTax, 2)

# Calculate the total cost
totalCost = subtotal + taxValue

# Calculate the leftover change
leftoverChange = jordanTotalCash - totalCost

# Print the results
print("Total Slices needed:%15d" % totalSlices)
print("Number of pizzas ordered:%9d" % numPizzasNeeded)
print("Number of slices leftover:%8d" % numSlicesLeftover)
print("Price per pizza: $12.99")
print("Subtotal:$", subtotal)
print("Tax:$", taxValue)
print("Total Cost:$", totalCost)
print("Leftover Change:$", round(leftoverChange, 2))

# Convert leftover change to different coins (using // and %)

quarters = int(leftoverChange // 0.25)
dimes = int((leftoverChange % 0.25) // 0.10)
nickles = int((leftoverChange % 0.10) // 0.05)
pennies = int((leftoverChange % 0.05) // 0.01)

#print the conversions
print("\n\n")
print("Leftover Change in Coins:")
print("Quarters:", quarters)
print("Dimes:", dimes)
print("Nickels:", nickles)
print("Pennies:", pennies)
            