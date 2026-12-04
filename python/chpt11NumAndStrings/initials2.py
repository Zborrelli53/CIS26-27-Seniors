##
# Section 11.12 - Input and Output, Pard1: User Input
##

# -- Example 1

print("\n\n")
first = input("Enter your first name: ")
second = input("Enter your best friend's first name: ")

initials = first[0] + "&" + second[0]
print(f"Initials: {initials}")

# -- Example 2: Reading an Integer (two-step version) --
userInput = input("How many bottles are you buying?: ")
bottles = int(userInput)        # "6" --> 6


# -- Example 3: Reading a Float (one-step version) --
price = float(input("Price per bottle: "))

total = bottles * price
print(f"Total Price: ${total}")

# -- Example 4: Why conversion matters --
a = input("Type a number: ")
b = input("Type another number: ")
print(f"Without converting: {a + b}")