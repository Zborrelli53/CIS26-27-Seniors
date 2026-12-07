##
# Section 11.13 - How to: Writing Simple Programs
# Vending machine that gives change in dollar coins and quarters.
#
# The 7-step process
#   1. Understand the problem: inputs = bill value, item price; outputs = dollar coins, quarters.
#   2. Work an example by hand: $5 bill, $2.25 item --> $2.75 change
#          --> 275 Pennies --> 2 dollar coins, 75 left --> 3 quarters
# 
#   3. Pseudocode: 
#       change due = 100 x bill value = item price in pennies
#       dollar coins = change due // 100
#       change due = changedue % 100
#       quarters = change due // 25
#   4. Variables and constants: all integers ( we use // and %)
#   5. Turn pseudocode into Python
#   6.  Add input and output
#   7. Put it together and test with the hand example

PENNIES_PER_DOLLAR = 100
PENNIES_PER_QUARTER = 25

#input (step 6)
billValue = int(input("Enter bill value ( 1 = $1 bill, 5 = $5 bill etc.): "))
itemPrice = int(input("Enter item price in pennies: "))

# Computations
changeDue = PENNIES_PER_DOLLAR * billValue - itemPrice
dollarCoins = changeDue // PENNIES_PER_DOLLAR
changeDue = changeDue % PENNIES_PER_DOLLAR
quarters = changeDue // PENNIES_PER_QUARTER

# Output (Step 6)
print("=" * 5 + " Vending Machine Application " + "=" * 5)
print("Dollar coins: %6d"  % dollarCoins)
print("Quarters %11d" % quarters)
print("=" * 39)