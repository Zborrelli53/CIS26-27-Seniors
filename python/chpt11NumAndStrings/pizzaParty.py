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

