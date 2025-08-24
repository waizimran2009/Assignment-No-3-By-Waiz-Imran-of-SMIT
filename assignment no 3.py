# ============================================================
#  ✨ STRING PROGRAMS ASSIGNMENT ✨

# 📘 PYTHON ASSIGNMENT NO 3 (By Waiz Imran)
# ============================================================

# ----------------------------------------
# QUESTION 1: Count vowels in a string
# ----------------------------------------
print("🔤 VOWEL COUNTING PROGRAM")
print("="*40)

string = input("👉 Enter your string: ")
vowels = "aeiouAEIOU"
count = 0

for i in string:
    if i in vowels:
        count += 1

print(f"✅ Number of vowels in your string = {count}")
print("="*40)


# ----------------------------------------
# QUESTION 2: Identify uppercase, lowercase, digits, spaces
# ----------------------------------------
print("🔎 STRING ANALYSIS PROGRAM")
print("="*50)

text = input("👉 Enter a string: ")

upper = lower = digit = space = 0

for i in text:
    if i.isupper():
        upper += 1
    elif i.islower():
        lower += 1
    elif i.isdigit():
        digit += 1
    elif i.isspace():
        space += 1

print("🔠 Uppercase letters:", upper)
print("🔡 Lowercase letters:", lower)
print("🔢 Digits:", digit)
print("␣ Whitespace characters:", space)
print("="*50)


# ----------------------------------------
# QUESTION 3: Swap first and last characters
# ----------------------------------------
print("🔄 STRING SWAP PROGRAM")
print("="*40)

s = input("👉 Enter your string: ")
print("new string:", s[-1]+s[1:-1]+s[0]if len(s)>1 else s)
print("="*40)


# ----------------------------------------
# QUESTION 4: Reverse a string
# ----------------------------------------
print("🔁 STRING REVERSAL PROGRAM")
print("="*40)

user = input("👉 Enter your string: ")
print("✅ Reversed string:", user[::-1])
print("="*40)


# ----------------------------------------
# QUESTION 5: Shift string one position to the left
# ----------------------------------------
print("\n⬅️  STRING LEFT SHIFT PROGRAM")
print("="*50)

s = input("👉 Enter your string: ")
if len(s) > 1:
    new_s = s[1:] + s[0]
else:
    new_s = s
print("✅ Shifted string:", new_s)
print("="*50)


# ----------------------------------------
# QUESTION 6: Print initials of a full name
# ----------------------------------------
print("🧑 NAME INITIALS PROGRAM")
print("="*40)

name = input("👉 Enter your full name (First Middle Last): ")
initials = name[0].upper() + ". "
for i in range(1, len(name)):
    if name[i] == " ":
        initials += name[i+1].upper() + ". "
print("✅ Initials:", initials)
print("="*40)


# ----------------------------------------
# QUESTION 7: Palindrome checker
# ----------------------------------------
print("🪞 PALINDROME CHECKER PROGRAM")
print("="*50)

word = input("👉 Enter a word: ")
if word == word[::-1]:
    print(f"✅ '{word}' is a Palindrome!")
else:
    print(f"❌ '{word}' is NOT a Palindrome!")
print("="*50)


# ----------------------------------------
# QUESTION 8: Rotate word SHIFT
# ----------------------------------------
print("\n🔃 WORD ROTATION PROGRAM")
print("="*40)

word = "SHIFT"
for i in range(len(word) + 1):
    rotated = word[i:] + word[:i]
    print(rotated)
print("="*40)


# ----------------------------------------
# QUESTION 9: Password validation
# ----------------------------------------
print("\n🔐 PASSWORD VALIDATION PROGRAM")
print("="*50)

password = input("👉 Enter your password: ")

upper = lower = digit = False

for i in password:
    if i.isupper():
        upper = True
    if i.islower():
        lower = True
    if i.isdigit():
        digit = True

if len(password) >= 8 and upper and lower and digit:
    print("✅ Your password is VALID. You may proceed! 🚀")
else:
    print("❌ Invalid password! Please follow the rules:")
    print("   1️⃣ At least 8 characters long")
    print("   2️⃣ At least 1 uppercase letter")
    print("   3️⃣ At least 1 lowercase letter")
    print("   4️⃣ At least 1 digit")
print("="*50)
