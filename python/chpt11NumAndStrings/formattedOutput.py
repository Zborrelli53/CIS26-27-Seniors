##
# Section 11.12 - Input and output, Part 2: Formatted Output
##

price = 1.215962441314554
quantity = 24
item = "Soda"

# -- Unformatted vs. formatted
print("Unformatted:", price)
print("Formatted:  %2.f" % price)

# -- Field width: right-justified in 10 characters --
print("[%10.2f]" % price)

# -- The three basic specifiers --
print("%d" % quantity)
print("%f" % price)
print("%s" % item)

# -- Specifier Cheat Sheet (Brackets show the field) --
print("\n\n")
print("[%5d]" %24)     # [   24]
print("[%05d]" % 24)   # [00024]
print("[%+5d]" % 24)   # [  +24]
print("[%9s]" % 24)    # [  Price:]
print("[%-9s]" % 24)   # [Price:  ]
print("[%d%%]" % 50)   # 50%  %%  prints one percent up

# -- Several values at once: use parentheses, matched left to right --
total = quantity * 1.25
print("Quantity: %d  Total: %10.2f" % (quantity, total))

# -- A neat table: left-justify labels, right-justify numbers --
print("\n\n")
print("%-10s %10d" % ("Quantity:", quantity))
print("%-10s %10.2f" % ("Price:", 17.29))

# -- Formatting also fixds roundoff display (Common Error 11.2.1) --
print("%2f" % (4.25 * 100))