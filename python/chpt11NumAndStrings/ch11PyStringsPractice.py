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