# ==============================================
# PART 1 - String literals and length (11.8)
#===============================================

print("---- PART 1 - String literals and length (11.8) -----")

greeting = "Hello"
reply = 'Hi There'
message = 'He said "hello"'

print(greeting)
print(reply)
print(message)

print(len("World!"))
print(len("Harry"))
empty = ""
print(len(empty))
print(len(" "))


# =====================================================
# PART 2 - Concatenation (+) and repetition (*) (11.8)
#======================================================
print("\n---- PART 2 - Concatenation (+) and repetition (*) (11.8) -----")

firstName = "Paul"
lastName = "Vile"
print(firstName + lastName)
print(firstName + " " + lastName)

equals = "=" * 30
print(equals)

print("Echo..." * 5)

# ======================================================
# PART 3 - Converting between numbers and strings(11.8)
#=======================================================]

agentID = 1729
name = "Agent " + str(agentID)
print(f"Welcome: {name}")

team = str(49) + "ers"
print(team)

price = float("17.29")             # text --> float
count = int("42")                  # text --> int
print(price + 1)                   # 18.29
print(count + 135)                 # 177
print(int(" 1729 "))               # Spaces Ignored
print(int("45") * float("1.5"))    # 67.5

print("Hwy" + " " + str(72))
print("\nWhat if data was stored wrong?")
print(int("42"))

# =====================================================
# PART 4 - Strings and characters: indexing (11.8)
#======================================================

print("\n---- Part 4: Indexing ----")
# S h a y d e n
# 0 1 2 3 4 5 6
name = "Shayden"
print(name)
first = name[0]
second = name[1]
last = name[len(name) - 1]
middle1 = name[len(name) // 2]
print(f"First letter: {first} \nSecond letter: {second} \nLast letter: {last} \nMiddle letter: {middle1}")

word = input("\nFirst name?: ")
middle = word[len(name) // 2]
print("Middle Letter: " + middle)

destination = "Eiffel Tower"
print("\n" + destination[0] + " " + destination[7])

name = "Ryan"
print(f"\n{len(name) - 1}") # IndexError

