# Day 46 - Reverse String & Palindrome

# ----------------------------
# Reverse using Slicing
# ----------------------------

text = "Python"
print(text[::-1])


# ----------------------------
# Reverse using Loop
# ----------------------------

text = "Python"
rev = ""

for ch in text:
    rev = ch + rev

print(rev)


# ----------------------------
# Reverse using Index Method
# ----------------------------

text = "Python"
rev = ""

for i in range(len(text) - 1, -1, -1):
    rev = rev + text[i]

print(rev)


# ----------------------------
# Palindrome Checker
# ----------------------------

text = input("Enter a string: ")

rev = text[::-1]

if text == rev:
    print("Palindrome")
else:
    print("Not Palindrome")


# ----------------------------
# Final Combined Program
# ----------------------------

text = input("Enter a string: ")

rev = text[::-1]

if text == rev:
    result = "Palindrome"
else:
    result = "Not Palindrome"

print("Original :", text)
print("Reverse  :", rev)
print("Result   :", result)