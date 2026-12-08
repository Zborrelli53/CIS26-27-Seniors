##
# Section xx - xx
#
# The 7-step process
#   1. Understand the problem: inputs = , outputs = 
#   2. Work an example by hand: $1.00 with 49-cent stamps
#       100 // 49 = 2 first-class stamps
#       100 - 2 * 49 = 2 penny stamps
#   3. Pseudocode: 
#       Read the number of dollars from the user
#       Convert dollars to pennies (dollars * 100)
#       First-cass stamps = pennies // stamp price
#       Change = pennies - firsat-class stamps * stamp price
#       Print the number of first-class stamps
#       Print the number of penny stamps (the change)
#       
#   4. Variables and constants: all integers
#   5. Turn pseudocode into Python
#   6.  Add input and output
#   7. Put it together and test with the hand example
#
# The book uses 49 cent stamps. Create constants for the things we do know
FIRST_CLASS_STAMP_PRICE = 49        # CENTS
PENNIES_PER_DOLLAR = 100

dollars = int(input("Enter number of dollars: "))

firstClassStamps = PENNIES_PER_DOLLAR * dollars // FIRST_CLASS_STAMP_PRICE
change = PENNIES_PER_DOLLAR * dollars - firstClassStamps * FIRST_CLASS_STAMP_PRICE

print(f"First Class stamps: {firstClassStamps:5d}")
print(f"Penny Stamps: {change:11d}")