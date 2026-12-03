## Zander, 12/2/26, I must build a program that prints a top secret profile for a fictional agent.

# -------------------------------------------
# Step 1: Input the data and print the title
# -------------------------------------------

agentFirst = "Tommy"
agentLast = "Toughenstein"
agentNumber = "482"
clearanceText = " 6 "
missionCity = "Super Bad Crime Town"
missionNote = "The mayor of Super Bad Crime Town has been kidnapped and is being held " \
"and tortured by the enemy. Infiltrate the enemy base in Super Bad Crime Town and rescue the mayor"
symbol = "🔒"

title = "# TOP SECRET AGENT DOSSIER #"
border = "#" * (len(title) + 4)

print("\n\n")
print(border)
print(title.upper())
print(border)

# -----------------------------------------
# Step 2: Build codename/email and print
# -----------------------------------------

codename = agentLast[:5].upper() + "-" + agentNumber
agentEmail = agentFirst.lower() + "." + agentLast.lower() + "@agency.gov"
print(f"Agent:      {agentFirst} {agentLast}")
print(f"Codename:   {codename}")
print(f"Email:      {agentEmail}")

# ------------------------------
# Step 3: Initials and Indexing
# ------------------------------

initials = agentFirst[0] + agentLast[0]
lastLetter = agentLast[-1]
middle = codename[len(codename) // 2]
nextClearance = int(clearanceText) + 1
print(f"Initials:   {initials}")
print(f"Last letter of last name: {lastLetter}")
print(f"Middle Character of Codename: {middle}")
print(f"Clearance:  level {clearanceText} (next level: {nextClearance})")

# ----------------------------------------------------
# Step 4: Encrypt the initials and redact the mission
# ----------------------------------------------------

encryptedInitials = chr(ord(agentFirst[0]) + 1) + chr(ord(agentLast[0]) + 1)
missionNote = missionNote.replace("Super Bad Crime Town", "[REDACTED]")
print(f"Encrypted Initials: {encryptedInitials}")
print(f"Mission:    {missionNote}")

#--------------------------------------
# Step 5: Escape sequences and Unicode
# -------------------------------------
handlerText = "\"Trust no one.\""
classified = symbol + " CLASSIFIED " + symbol
print(f"Handler says: {handlerText}")
print(f"File: C:\\Agence\\Dossiers\\{codename}.txt")
print(f"Status: ACTIVE")
print(f"Review: PENDING")
print(f"{classified} (symbol code: {ord(symbol)})")
print(border)
